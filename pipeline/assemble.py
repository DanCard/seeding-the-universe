#!/usr/bin/env python3
"""Shared 1080p 24fps episode assembler for SEEDING THE UNIVERSE.

Reads any self-contained episode folder `videos/<arc>/<slug>/`:
  - timeline.py   (defines SLUG, TIMELINE: list[Shot])
  - clips/        (Flow or H3 mp4s; auto-fallback to frames/ Ken Burns if absent)
  - frames/       (16:9 keyframes: .jpg/.png/.webp)
  - audio/        (VO .mp3s + score_bed.wav)
  - out/          (timestamped <SLUG>-YYYYMMDD-HHMMSS.mp4; older renders -> out/archive/)

Canon watermark rules (2026-12-12):
  - 20% opaque slowly drifting "© Daniel Cardenas" on every visual shot, unique path per shot.
  - Single 20% drifting "© 2026 Daniel Cardenas · All rights reserved" on text-only cards.
  - Closing credit card carries its own static 50%-opaque copyright line with no duplicate.

Usage:
  python3 -m pipeline.assemble videos/01-solar-system/<slug> --check
  python3 -m pipeline.assemble videos/01-solar-system/<slug>
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime
import importlib.util
import shutil
import subprocess
import tempfile
from pathlib import Path

WIDTH = 1920
HEIGHT = 1080
FPS = 24
AUDIO_RATE = 48000
WATERMARK_OPACITY = 0.20

FONT_LIGHT = "/usr/share/fonts/truetype/noto/NotoSans-Light.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_FALLBACK = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

WATERMARK_PATHS: tuple[tuple[float, float, float, float], ...] = (
    (0.06, 0.08, 0.20, 0.08),
    (0.84, 0.14, 0.72, 0.24),
    (0.08, 0.84, 0.20, 0.76),
    (0.76, 0.86, 0.62, 0.86),
    (0.10, 0.30, 0.10, 0.50),
    (0.82, 0.58, 0.82, 0.38),
    (0.32, 0.10, 0.48, 0.14),
    (0.56, 0.84, 0.40, 0.80),
    (0.14, 0.64, 0.28, 0.54),
    (0.72, 0.26, 0.58, 0.34),
    (0.24, 0.16, 0.38, 0.12),
    (0.46, 0.66, 0.64, 0.66),
    (0.12, 0.46, 0.26, 0.46),
    (0.74, 0.70, 0.60, 0.62),
    (0.18, 0.22, 0.32, 0.28),
    (0.68, 0.44, 0.54, 0.50),
    (0.36, 0.78, 0.52, 0.74),
    (0.28, 0.36, 0.42, 0.30),
)


@dataclass(frozen=True)
class Shot:
    kind: str  # "visual" | "card"
    duration: float
    clip_name: str = ""
    still_name: str = ""
    vo_name: str = ""
    fade_in: float = 0.25
    fade_out: float = 0.25
    lines: tuple[str, ...] = ()
    subtitle: str = ""
    main_title: bool = False
    banner_title: str = ""
    banner_sub: str = ""
    hud_lines: tuple[str, ...] = ()
    hud_color: str = "0x5CE1E6"
    ken_burns: str = "zoom_in"
    label: str = ""
    native_audio: bool = False  # True = 1.0x real-time clip playback preserving native lip-synced dialogue & SFX
    clip_sfx_vol: float = 0.0   # >0 mixes clip's own native SFX track (0:a:0) underneath VO at this volume


def pick_font(bold: bool = False) -> str:
    target = FONT_BOLD if bold else FONT_LIGHT
    return target if Path(target).exists() else FONT_FALLBACK


def run_ffmpeg(args: list[str]) -> None:
    proc = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed:\n{' '.join(args)}\n{proc.stderr[-1600:]}")


def probe_duration(path: Path) -> float | None:
    proc = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    )
    if proc.returncode != 0 or not proc.stdout.strip():
        return None
    try:
        return float(proc.stdout.strip())
    except ValueError:
        return None


def resolve_clip(clips_dir: Path, shot: Shot) -> Path | None:
    if not shot.clip_name or not clips_dir.exists():
        return None
    exact = clips_dir / shot.clip_name
    if exact.exists():
        return exact
    exact_mp4 = clips_dir / f"{shot.clip_name}.mp4"
    if exact_mp4.exists():
        return exact_mp4
    # Require delimiter after clip_name so "s03" never matches "s03a_*" or "s03b_*".
    matches = sorted(
        list(clips_dir.glob(f"{shot.clip_name}_*.mp4")) + list(clips_dir.glob(f"{shot.clip_name}-*.mp4")),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    return matches[0] if matches else None


def resolve_still(frames_dir: Path, shot: Shot) -> Path | None:
    if not shot.still_name:
        return None
    p = frames_dir / shot.still_name
    if p.exists():
        return p
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        alt = p.with_suffix(ext)
        if alt.exists():
            return alt
    return None


def resolve_vo(audio_dir: Path, shot: Shot) -> Path | None:
    if not shot.vo_name:
        return None
    p = audio_dir / shot.vo_name
    return p if p.exists() else None


def target_duration(shot: Shot, vo_path: Path | None) -> float:
    dur = shot.duration
    if vo_path is not None:
        vo_dur = probe_duration(vo_path)
        if vo_dur is not None:
            dur = max(dur, vo_dur + 0.90)
    return dur


def build_watermark_filter(
    tmp_dir: Path, tag: str, dur: float, idx: int, text: str = "\u00a9 Daniel Cardenas"
) -> str:
    x0, y0, x1, y1 = WATERMARK_PATHS[idx % len(WATERMARK_PATHS)]
    wm_file = tmp_dir / f"{tag}_wm.txt"
    wm_file.write_text(text, encoding="utf-8")
    font = pick_font(bold=False)
    x_expr = f"{x0 * WIDTH:.1f}+{(x1 - x0) * WIDTH:.1f}*(t/{max(dur, 0.1):.3f})"
    y_expr = f"{y0 * HEIGHT:.1f}+{(y1 - y0) * HEIGHT:.1f}*(t/{max(dur, 0.1):.3f})"
    return (
        f"drawtext=fontfile='{font}':textfile='{wm_file}':expansion=none:"
        f"fontcolor=white@{WATERMARK_OPACITY:.2f}:fontsize=22:"
        f"shadowcolor=black@0.18:shadowx=1:shadowy=1:"
        f"x='{x_expr}':y='{y_expr}'"
    )


def build_banner_filters(shot: Shot, dur: float, tmp_dir: Path, tag: str) -> list[str]:
    if not shot.banner_title:
        return []
    t0, t1 = 0.25, 0.70
    t3 = max(t1 + 0.5, dur - 0.25)
    t2 = max(t1 + 0.1, t3 - 0.40)
    alpha = (
        f"if(lt(t,{t0:.2f}),0,"
        f"if(lt(t,{t1:.2f}),(t-{t0:.2f})/{t1-t0:.2f},"
        f"if(lt(t,{t2:.2f}),1,"
        f"if(lt(t,{t3:.2f}),({t3:.2f}-t)/{t3-t2:.2f},0))))"
    )
    f_bold = pick_font(bold=True)
    f_light = pick_font(bold=False)
    t_file = tmp_dir / f"{tag}_bt.txt"
    t_file.write_text(shot.banner_title, encoding="utf-8")
    parts = [
        f"drawbox=x=76:y=936:w=4:h=64:color=white@0.85:t=fill:enable='between(t,{t0:.2f},{t3:.2f})'",
        f"drawtext=fontfile='{f_bold}':textfile='{t_file}':expansion=none:"
        f"fontcolor=white:fontsize=34:shadowcolor=black@0.90:shadowx=2:shadowy=2:"
        f"x=98:y=936:alpha='{alpha}'",
    ]
    if shot.banner_sub:
        s_file = tmp_dir / f"{tag}_bs.txt"
        s_file.write_text(shot.banner_sub, encoding="utf-8")
        parts.append(
            f"drawtext=fontfile='{f_light}':textfile='{s_file}':expansion=none:"
            f"fontcolor=0xD8E4F0:fontsize=22:shadowcolor=black@0.90:shadowx=2:shadowy=2:"
            f"x=98:y=978:alpha='{alpha}'"
        )
    return parts


def build_hud_filters(shot: Shot, dur: float, tmp_dir: Path, tag: str) -> list[str]:
    if not shot.hud_lines:
        return []
    f_bold = pick_font(bold=True)
    f_light = pick_font(bold=False)
    n = len(shot.hud_lines)
    bw = 540
    bh = 24 + n * 38
    bx = WIDTH - bw - 76
    by = 66
    t_start = 0.45
    t_end = max(t_start + 0.5, dur - 0.30)
    parts = [
        f"drawbox=x={bx}:y={by}:w={bw}:h={bh}:color=black@0.62:t=fill:enable='between(t,{t_start:.2f},{t_end:.2f})'",
        f"drawbox=x={bx}:y={by}:w=5:h={bh}:color={shot.hud_color}@0.95:t=fill:enable='between(t,{t_start:.2f},{t_end:.2f})'",
    ]
    for idx, line in enumerate(shot.hud_lines):
        lf = tmp_dir / f"{tag}_hud_{idx}.txt"
        lf.write_text(line, encoding="utf-8")
        font = f_bold if idx == 0 else f_light
        col = shot.hud_color if idx == 0 else "white"
        parts.append(
            f"drawtext=fontfile='{font}':textfile='{lf}':expansion=none:fontcolor={col}:fontsize=24:"
            f"shadowcolor=black@0.85:shadowx=1:shadowy=1:"
            f"x={bx + 20}:y={by + 16 + idx * 38}:enable='between(t,{t_start:.2f},{t_end:.2f})'"
        )
    return parts


def _build_card_segment(audio_dir: Path, out_path: Path, shot: Shot, idx: int, tmp_dir: Path) -> float:
    vo_path = resolve_vo(audio_dir, shot)
    dur = target_duration(shot, vo_path)
    filters: list[str] = []
    main_font = pick_font(bold=True)
    sub_font = pick_font(bold=False)
    main_size = 76 if shot.main_title else 58
    line_spacing = 72
    n = len(shot.lines)
    base_y = (HEIGHT // 2) - ((n - 1) * line_spacing) // 2 - (34 if shot.subtitle else 0)

    for lidx, line in enumerate(shot.lines):
        lf = tmp_dir / f"{out_path.stem}_l{lidx}.txt"
        lf.write_text(line, encoding="utf-8")
        filters.append(
            f"drawtext=fontfile='{main_font}':textfile='{lf}':expansion=none:"
            f"fontcolor=white:fontsize={main_size}:x=(w-text_w)/2:y={base_y + lidx * line_spacing}-text_h/2"
        )
    if shot.subtitle:
        sub_y = base_y + n * line_spacing + 18
        for sidx, sline in enumerate(shot.subtitle.split("\n")):
            sf = tmp_dir / f"{out_path.stem}_s{sidx}.txt"
            sf.write_text(sline, encoding="utf-8")
            color = "white@0.50" if "\u00a9" in sline else "0xCCCCCC"
            filters.append(
                f"drawtext=fontfile='{sub_font}':textfile='{sf}':expansion=none:"
                f"fontcolor={color}:fontsize=26:x=(w-text_w)/2:y={sub_y + sidx * 42}-text_h/2"
            )
    if "\u00a9" not in shot.subtitle:
        filters.append(
            build_watermark_filter(
                tmp_dir, out_path.stem, dur, idx,
                text="\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
            )
        )
    if shot.fade_in > 0:
        filters.append(f"fade=t=in:st=0:d={shot.fade_in:.3f}")
    if shot.fade_out > 0:
        filters.append(f"fade=t=out:st={max(0.0, dur - shot.fade_out):.3f}:d={shot.fade_out:.3f}")

    if vo_path is not None:
        run_ffmpeg([
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s={WIDTH}x{HEIGHT}:r={FPS}:d={dur:.3f}",
            "-i", str(vo_path),
            "-vf", ",".join(filters),
            "-af", f"aresample={AUDIO_RATE},aformat=channel_layouts=stereo,adelay=300|300,apad=whole_dur={dur:.3f},volume=1.18",
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}",
            str(out_path),
        ])
    else:
        run_ffmpeg([
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s={WIDTH}x{HEIGHT}:r={FPS}:d={dur:.3f}",
            "-f", "lavfi", "-i", f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={dur:.3f}",
            "-vf", ",".join(filters),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}",
            str(out_path),
        ])
    return dur


def _build_visual_segment(
    clips_dir: Path, frames_dir: Path, audio_dir: Path,
    out_path: Path, shot: Shot, idx: int, tmp_dir: Path,
) -> tuple[float, str]:
    vo_path = resolve_vo(audio_dir, shot)
    dur = target_duration(shot, vo_path)
    clip_path = resolve_clip(clips_dir, shot)
    still_path = resolve_still(frames_dir, shot)

    overlays = [
        *build_banner_filters(shot, dur, tmp_dir, out_path.stem),
        *build_hud_filters(shot, dur, tmp_dir, out_path.stem),
        build_watermark_filter(tmp_dir, out_path.stem, dur, idx),
    ]
    if shot.fade_in > 0:
        overlays.append(f"fade=t=in:st=0:d={shot.fade_in:.3f}")
    if shot.fade_out > 0:
        overlays.append(f"fade=t=out:st={max(0.0, dur - shot.fade_out):.3f}:d={shot.fade_out:.3f}")

    if clip_path is not None:
        src_dur = probe_duration(clip_path) or dur
        if shot.native_audio:
            # Action-film mode: strictly 1.0x real-time (zero slow-mo stretch), preserving native dialogue & SFX!
            dur = src_dur
            vf_parts = [
                f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase",
                f"crop={WIDTH}:{HEIGHT}",
                f"fps={FPS}",
                *overlays,
            ]
            # Re-evaluate fade_out / watermark durations cleanly for exact 1.0x src_dur
            overlays_1x = [
                *build_banner_filters(shot, dur, tmp_dir, out_path.stem),
                *build_hud_filters(shot, dur, tmp_dir, out_path.stem),
                build_watermark_filter(tmp_dir, out_path.stem, dur, idx),
            ]
            if shot.fade_in > 0:
                overlays_1x.append(f"fade=t=in:st=0:d={shot.fade_in:.3f}")
            if shot.fade_out > 0:
                overlays_1x.append(f"fade=t=out:st={max(0.0, dur - shot.fade_out):.3f}:d={shot.fade_out:.3f}")
            vf_parts = [
                f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase",
                f"crop={WIDTH}:{HEIGHT}",
                f"fps={FPS}",
                *overlays_1x,
            ]
            af_1x = f"loudnorm=I=-16:TP=-1.5:LRA=11,aresample={AUDIO_RATE},aformat=channel_layouts=stereo"
            cmd = [
                "ffmpeg", "-y", "-i", str(clip_path),
                "-vf", ",".join(vf_parts),
                "-af", af_1x,
                "-map", "0:v:0", "-map", "0:a:0",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                "-c:a", "aac", "-ar", str(AUDIO_RATE), "-ac", "2", "-b:a", "192k", "-t", f"{dur:.3f}",
                str(out_path),
            ]
            run_ffmpeg(cmd)
            return dur, f"VIDEO 1x+SFX ({clip_path.name})"

        pts_scale = max(1.0, dur / max(src_dur, 0.5))
        vf_parts = [
            f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase",
            f"crop={WIDTH}:{HEIGHT}",
            f"setpts={pts_scale:.4f}*PTS",
            f"fps={FPS}",
            *overlays,
        ]
        cmd = ["ffmpeg", "-y", "-i", str(clip_path)]
        if vo_path is not None and shot.clip_sfx_vol > 0.0:
            cmd.extend(["-i", str(vo_path)])
            fc = (
                f"[0:a]aresample={AUDIO_RATE},aformat=channel_layouts=stereo,atrim=0:{dur:.3f},apad=whole_dur={dur:.3f},volume={shot.clip_sfx_vol:.3f}[sfx];"
                f"[1:a]aresample={AUDIO_RATE},aformat=channel_layouts=stereo,adelay=250|250,apad=whole_dur={dur:.3f},volume=1.18[vo];"
                f"[sfx][vo]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[aout]"
            )
            cmd.extend(["-vf", ",".join(vf_parts), "-filter_complex", fc, "-map", "0:v:0", "-map", "[aout]"])
        elif vo_path is not None:
            cmd.extend(["-i", str(vo_path)])
            af = f"aresample={AUDIO_RATE},aformat=channel_layouts=stereo,adelay=300|300,apad=whole_dur={dur:.3f},volume=1.18"
            cmd.extend(["-vf", ",".join(vf_parts), "-af", af, "-map", "0:v:0", "-map", "1:a:0"])
        else:
            cmd.extend(["-f", "lavfi", "-i", f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={dur:.3f}"])
            cmd.extend(["-vf", ",".join(vf_parts), "-map", "0:v:0", "-map", "1:a:0"])
        cmd.extend([
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}",
            str(out_path),
        ])
        run_ffmpeg(cmd)
        return dur, f"VIDEO ({clip_path.name})"

    if still_path is None:
        raise FileNotFoundError(f"Missing both clip and still for {shot.label}")

    frames = max(1, int(round(dur * FPS)))
    if shot.ken_burns == "zoom_out":
        zp = f"zoompan=z='1.12-0.10*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}"
    elif shot.ken_burns == "pan_right":
        zp = f"zoompan=z='1.10':x='(iw-iw/zoom)*on/{frames}':y='ih/2-(ih/zoom/2)':d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}"
    elif shot.ken_burns == "pan_left":
        zp = f"zoompan=z='1.10':x='(iw-iw/zoom)*(1-on/{frames})':y='ih/2-(ih/zoom/2)':d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}"
    else:
        zp = f"zoompan=z='1.00+0.10*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}"

    vf_parts = [
        f"scale={WIDTH*2}:{HEIGHT*2}:force_original_aspect_ratio=increase",
        f"crop={WIDTH*2}:{HEIGHT*2}",
        zp,
        "format=yuv420p",
        *overlays,
    ]
    cmd = ["ffmpeg", "-y", "-i", str(still_path)]
    if vo_path is not None:
        cmd.extend(["-i", str(vo_path)])
        af = f"aresample={AUDIO_RATE},aformat=channel_layouts=stereo,adelay=300|300,apad=whole_dur={dur:.3f},volume=1.18"
        cmd.extend(["-vf", ",".join(vf_parts), "-af", af, "-map", "0:v:0", "-map", "1:a:0"])
    else:
        cmd.extend(["-f", "lavfi", "-i", f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={dur:.3f}"])
        cmd.extend(["-vf", ",".join(vf_parts), "-map", "0:v:0", "-map", "1:a:0"])
    cmd.extend([
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}",
        str(out_path),
    ])
    run_ffmpeg(cmd)
    return dur, f"STILL ({still_path.name})"


def _load_timeline(episode_dir: Path):
    tl_path = episode_dir / "timeline.py"
    if not tl_path.exists():
        raise FileNotFoundError(f"Missing {tl_path}")
    spec = importlib.util.spec_from_file_location("episode_timeline", tl_path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


def assemble_episode(episode_dir: Path, check_only: bool = False) -> Path | None:
    ep_dir = episode_dir.resolve()
    mod = _load_timeline(ep_dir)
    slug = str(getattr(mod, "SLUG", ep_dir.name))
    timeline: list[Shot] = list(mod.TIMELINE)

    clips_dir = ep_dir / "clips"
    frames_dir = ep_dir / "frames"
    audio_dir = ep_dir / "audio"
    out_dir = ep_dir / "out"

    if check_only:
        for idx, shot in enumerate(timeline, 1):
            vo = resolve_vo(audio_dir, shot)
            vo_s = f"{probe_duration(vo):.2f}s" if vo else "-"
            if shot.kind == "card":
                src = "CARD"
            else:
                c = resolve_clip(clips_dir, shot)
                s = resolve_still(frames_dir, shot)
                src = f"VIDEO:{c.name}" if c else (f"STILL:{s.name}" if s else "MISSING")
            print(f"{idx:2d}. {shot.label:48s} | {src:22s} | VO: {vo_s}")
        return None

    out_dir.mkdir(parents=True, exist_ok=True)
    archive_dir = out_dir / "archive"
    for old in out_dir.glob(f"{slug}-*.mp4"):
        archive_dir.mkdir(parents=True, exist_ok=True)
        dest = archive_dir / old.name
        shutil.move(str(old), str(dest))
        print(f"  Archived previous render -> out/archive/{old.name}")

    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    final_mp4 = out_dir / f"{slug}-{ts}.mp4"

    with tempfile.TemporaryDirectory(prefix=f"{slug}_build_") as tmp:
        tmp_dir = Path(tmp)
        seg_files: list[Path] = []
        total_dur = 0.0
        for idx, shot in enumerate(timeline):
            seg_path = tmp_dir / f"seg_{idx:02d}.mp4"
            if shot.kind == "card":
                dur = _build_card_segment(audio_dir, seg_path, shot, idx, tmp_dir)
                src_info = "CARD"
            else:
                dur, src_info = _build_visual_segment(
                    clips_dir, frames_dir, audio_dir, seg_path, shot, idx, tmp_dir
                )
            seg_files.append(seg_path)
            total_dur += dur
            print(f"  [{idx+1:02d}/{len(timeline)}] {shot.label:46s} | {dur:5.2f}s | {src_info}")

        concat_list = tmp_dir / "concat.txt"
        concat_list.write_text("\n".join(f"file '{p}'" for p in seg_files) + "\n", encoding="utf-8")
        joined_mp4 = tmp_dir / "joined.mp4"
        run_ffmpeg([
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17",
            "-c:a", "aac", "-b:a", "192k",
            str(joined_mp4),
        ])

        score_wav = audio_dir / "score_bed.wav"
        score_vol = float(getattr(mod, "SCORE_VOLUME", 0.34))
        if score_wav.exists() and score_vol > 0.0:
            run_ffmpeg([
                "ffmpeg", "-y",
                "-i", str(joined_mp4),
                "-i", str(score_wav),
                "-filter_complex",
                f"[1:a]atrim=0:{total_dur:.3f},afade=t=out:st={max(0.0, total_dur-2.5):.3f}:d=2.5,volume={score_vol:.3f}[bg];"
                f"[0:a][bg]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[aout]",
                "-map", "0:v:0", "-map", "[aout]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                str(final_mp4),
            ])
        else:
            shutil.copy2(joined_mp4, final_mp4)

    print(f"\nDONE! Built {total_dur:.1f}s ({len(timeline)} shots) -> {final_mp4}")
    return final_mp4


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble a SEEDING THE UNIVERSE episode into 1080p MP4.")
    parser.add_argument("episode_dir", type=Path, help="Path to episode folder containing timeline.py")
    parser.add_argument("--check", action="store_true", help="Inspect clip/frame/VO readiness without rendering.")
    args = parser.parse_args()
    assemble_episode(args.episode_dir, check_only=args.check)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
