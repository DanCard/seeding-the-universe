#!/usr/bin/env python3
"""Shared edge-tts narration & ambient synth score generator for SEEDING THE UNIVERSE.

Honors canon voice-casting preference (2026-12-13):
  Alternate scene-by-scene between higher-pitched women's voices and/or male voices.

Usage:
  python3 -m pipeline.audio videos/01-solar-system/<slug>
  python3 -m pipeline.audio videos/01-solar-system/<slug> --only vo_02.mp3
"""
from __future__ import annotations

import argparse
import asyncio
import importlib.util
import math
import subprocess
import tempfile
import wave
from pathlib import Path

import edge_tts
import numpy as np

# Canon voice roster (higher-pitched female leads + ultra-high NOVA/ANA + alternating male voices)
VOICES: dict[str, tuple[str, str, str]] = {
    "EMMA":   ("en-US-EmmaMultilingualNeural",   "+0%", "+8Hz"),
    "NOVA":   ("en-US-AriaNeural",               "+2%", "+22Hz"),  # ultra-high-pitched luminous female
    "ANA":    ("en-US-AnaNeural",                "+0%", "+6Hz"),   # naturally ultra-high youthful female
    "AVA":    ("en-US-AvaMultilingualNeural",    "+0%", "+4Hz"),
    "ARIA":   ("en-US-AriaNeural",               "+0%", "+6Hz"),
    "JENNY":  ("en-US-JennyNeural",              "+0%", "+5Hz"),
    "ANDREW": ("en-US-AndrewMultilingualNeural", "+0%", "+0Hz"),
    "BRIAN":  ("en-US-BrianMultilingualNeural",  "+0%", "+0Hz"),
}

SCORE_PRESETS: dict[str, tuple[float, list[tuple[float, ...]]]] = {
    "jovian_dm": (
        72.0,
        [
            (73.42, 110.00, 146.83, 174.61, 220.00),  # Dm
            (58.27,  87.31, 116.54, 174.61, 233.08),  # Bb
            (87.31, 130.81, 174.61, 220.00, 261.63),  # F
            (65.41,  98.00, 130.81, 196.00, 261.63),  # C
        ],
    ),
    "forge_cm": (
        84.0,
        [
            (65.41,  98.00, 130.81, 155.56, 196.00),  # Cm
            (51.91,  77.78, 103.83, 155.56, 207.65),  # Ab
            (77.78, 116.54, 155.56, 196.00, 233.08),  # Eb
            (49.00,  98.00, 130.81, 146.83, 196.00),  # Gsus4
        ],
    ),
    "cosmic_am": (
        64.0,
        [
            (55.00, 110.00, 164.81, 220.00, 261.63),  # Am
            (43.65,  87.31, 130.81, 174.61, 220.00),  # F
            (65.41,  98.00, 130.81, 196.00, 261.63),  # C
            (49.00,  98.00, 146.83, 196.00, 246.94),  # G
        ],
    ),
}


def probe_duration(path: Path) -> float:
    proc = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True,
    )
    return float(proc.stdout.strip())


async def _synth_part(text: str, speaker: str, out_path: Path) -> None:
    voice, rate, pitch = VOICES[speaker.upper()]
    last_err: Exception | None = None
    for attempt in range(1, 5):
        try:
            comm = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)
            await comm.save(str(out_path))
            return
        except Exception as exc:
            last_err = exc
            print(f"  [retry {attempt}/4] {out_path.name}: {type(exc).__name__}")
            await asyncio.sleep(1.5 * attempt)
    if last_err:
        raise last_err


def _concat_parts(parts: list[tuple[Path, float]], out_mp3: Path) -> None:
    if len(parts) == 1 and parts[0][1] <= 0.0:
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(parts[0][0]), "-c:a", "libmp3lame", "-b:a", "192k", str(out_mp3)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True,
        )
        return

    cmd = ["ffmpeg", "-y"]
    nodes: list[str] = []
    idx = 0
    for p, pause_s in parts:
        cmd.extend(["-i", str(p)])
        nodes.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo[a{idx}]")
        idx += 1
        if pause_s > 0.0:
            cmd.extend(["-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={pause_s:.3f}"])
            nodes.append(f"[{idx}:a]aformat=channel_layouts=stereo[a{idx}]")
            idx += 1
    inputs = "".join(f"[a{i}]" for i in range(idx))
    nodes.append(f"{inputs}concat=n={idx}:v=0:a=1[out]")
    cmd.extend([
        "-filter_complex", ";".join(nodes),
        "-map", "[out]",
        "-c:a", "libmp3lame", "-b:a", "192k",
        str(out_mp3),
    ])
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)


async def synth_dialogue(
    audio_dir: Path,
    dialogue: list[tuple[str, list[tuple[str, str, float]]]],
    only: set[str] | None = None,
) -> None:
    audio_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="stu_tts_") as tmp:
        tmp_dir = Path(tmp)
        for filename, segments in dialogue:
            if only and filename not in only:
                continue
            parts: list[tuple[Path, float]] = []
            for idx, (speaker, text, pause_s) in enumerate(segments):
                part_mp3 = tmp_dir / f"{Path(filename).stem}_p{idx}.mp3"
                await _synth_part(text, speaker, part_mp3)
                parts.append((part_mp3, pause_s))
                await asyncio.sleep(0.25)
            out_path = audio_dir / filename
            _concat_parts(parts, out_path)
            dur = probe_duration(out_path)
            summary = " / ".join(f"{spk}: {txt[:38]}..." for spk, txt, _ in segments)
            print(f"  {filename:26s} | {dur:5.2f}s | {summary}")


def generate_score_bed(
    out_wav: Path,
    duration_s: float = 210.0,
    preset: str = "cosmic_am",
    sr: int = 48000,
) -> None:
    bpm, chords = SCORE_PRESETS.get(preset, SCORE_PRESETS["cosmic_am"])
    n = int(duration_s * sr)
    t = np.linspace(0.0, duration_s, n, endpoint=False, dtype=np.float64)
    seg = 15.0
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)

    root = chords[0][0]
    pulse = 0.68 + 0.32 * np.maximum(0.0, np.sin(2.0 * math.pi * (bpm / 60.0) * t)) ** 5
    sub = (0.35 * np.sin(2.0 * math.pi * (root * 0.5) * t) + 0.22 * np.sin(2.0 * math.pi * root * t)) * pulse
    left += sub
    right += sub

    for idx in range(int(math.ceil(duration_s / seg)) + 1):
        chord = chords[idx % len(chords)]
        center = idx * seg + seg * 0.5
        dist = np.abs(t - center)
        w = np.where(dist < seg, 0.5 * (1.0 + np.cos(math.pi * dist / seg)), 0.0)
        if not np.any(w > 1e-4):
            continue
        pad_l = np.zeros(n, dtype=np.float64)
        pad_r = np.zeros(n, dtype=np.float64)
        weights = (0.25, 0.19, 0.14, 0.10, 0.06)
        for fi, (freq, amp) in enumerate(zip(chord, weights)):
            detune = 1.0 + (0.0022 if fi % 2 == 0 else -0.0022)
            phase = fi * 0.9
            pad_l += amp * np.sin(2.0 * math.pi * freq * t + phase)
            pad_r += amp * np.sin(2.0 * math.pi * (freq * detune) * t + phase + 0.35)
        left += pad_l * w
        right += pad_r * w

    left *= np.clip(t / 2.0, 0.0, 1.0) * np.clip((duration_s - t) / 3.5, 0.0, 1.0)
    right *= np.clip(t / 2.0, 0.0, 1.0) * np.clip((duration_s - t) / 3.5, 0.0, 1.0)

    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-9)
    scale = 0.21 / peak
    stereo = np.stack([left * scale, right * scale], axis=-1)
    pcm = np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16)

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
    print(f"  Generated '{preset}' score bed ({duration_s:.0f}s) -> {out_wav}")


def _load_timeline(episode_dir: Path):
    tl_path = episode_dir / "timeline.py"
    if not tl_path.exists():
        raise FileNotFoundError(f"Missing {tl_path}")
    spec = importlib.util.spec_from_file_location("episode_timeline", tl_path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate VO and score bed for a SEEDING THE UNIVERSE episode.")
    parser.add_argument("episode_dir", type=Path, help="Path to episode folder containing timeline.py")
    parser.add_argument("--only", nargs="*", help="Regenerate only specific VO mp3 filename(s).")
    parser.add_argument("--score-only", action="store_true", help="Only regenerate score_bed.wav.")
    args = parser.parse_args()

    ep_dir = args.episode_dir.resolve()
    mod = _load_timeline(ep_dir)
    audio_dir = ep_dir / "audio"

    if not args.score_only:
        dialogue = getattr(mod, "DIALOGUE", [])
        only = set(args.only) if args.only else None
        print(f"Synthesizing narration for {ep_dir.name}...")
        asyncio.run(synth_dialogue(audio_dir, dialogue, only=only))

    if args.score_only or not args.only:
        score_dur = float(getattr(mod, "SCORE_DURATION", 210.0))
        score_preset = str(getattr(mod, "SCORE_PRESET", "cosmic_am"))
        generate_score_bed(audio_dir / "score_bed.wav", duration_s=score_dur, preset=score_preset)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
