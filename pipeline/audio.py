#!/usr/bin/env python3
"""Shared narration (Kokoro-82M local + edge-tts) & ambient synth score generator.

Honors canon character-specific voice casting (2026-12-25):
  Each recurring character owns a permanent, distinct voice across explainers and stories.

Usage:
  python3 -m pipeline.audio videos/01-solar-system/<slug>
  python3 -m pipeline.audio videos/01-solar-system/<slug> --only vo_02.mp3
"""
from __future__ import annotations

import argparse
import asyncio
import importlib.util
import math
import os
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

# Auto-switch into repo .venv when invoked via system python3 so kokoro_onnx + edge_tts both work
_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))
_VENV_PY = _REPO_ROOT / ".venv" / "bin" / "python"
if _VENV_PY.exists() and Path(sys.executable).resolve() != _VENV_PY.resolve():
    try:
        import kokoro_onnx  # noqa: F401
    except ImportError:
        os.execv(str(_VENV_PY), [str(_VENV_PY), "-m", "pipeline.audio", *sys.argv[1:]])

import edge_tts
import numpy as np

# Permanent character voice roster (3 Female + 3 Male):
#   ("kokoro", voice_name, lang, speed)
#   ("edge",   voice_name, rate, pitch)
VOICES: dict[str, tuple[str, str, str, str]] = {
    # Female Leads (voice strictly matched to character appearance — canon 2026-12-26)
    "NOVA":   ("kokoro", "jf_alpha",             "en-us", "1.02"),  # Immortal female android (Japanese facial aesthetic, bright Japanese-English timbre)
    "SOLA":   ("kokoro", "af_bella",             "en-us", "1.02"),  # Albedo Lineage — Blonde/Yellow Hair (clean native English)
    "LYRA":   ("kokoro", "af_bella",             "en-us", "1.02"),  # Albedo Lineage — Blonde/Yellow Hair (Arc I/II, clean native English)
    "VELA":   ("kokoro", "af_sky",               "en-us", "1.02"),  # Albedo Lineage — Blonde Lead Ep 1.1 (clean native English)
    "RHEA":   ("kokoro", "af_sky",               "en-us", "1.02"),  # Albedo Lineage — Arc III (clean native English)
    # Action Episode Rivals / Guest Leads
    "KIRA":   ("kokoro", "bf_emma",              "en-gb", "1.04"),  # Starfarer Strike Commander (Ep 1.1 rival — sharp British command tone)
    # Male Specialists / Directors
    "ARTHUR": ("kokoro", "bm_george",            "en-gb", "1.00"),  # Senior British Orbital Physicist (classic BBC tone)
    "VIKTOR": ("edge",   "pl-PL-MarekNeural",    "+0%",   "+0Hz"),  # Slavic Chief Mass-Driver & Industrial Engineer
    "RYAN":   ("edge",   "en-GB-RyanNeural",     "+0%",   "+0Hz"),  # Modern British Mission Flight Director
    # Legacy aliases (mapped onto locked cast so older scripts stay compatible)
    "EMMA":   ("edge",   "zh-CN-XiaoxiaoNeural", "+0%",   "+0Hz"),
    "ANDREW": ("kokoro", "bm_george",            "en-gb", "1.00"),
    "BRIAN":  ("edge",   "en-GB-RyanNeural",     "+0%",   "+0Hz"),
    "ANA":    ("edge",   "en-US-AnaNeural",      "+0%",   "+0Hz"),
}

_KOKORO_INSTANCE = None


def _get_kokoro():
    global _KOKORO_INSTANCE
    if _KOKORO_INSTANCE is None:
        from kokoro_onnx import Kokoro
        model_path = Path(os.path.expanduser("~/.cache/kokoro-onnx/kokoro-v1.0.onnx"))
        voices_path = Path(os.path.expanduser("~/.cache/kokoro-onnx/voices-v1.0.bin"))
        if not model_path.exists() or not voices_path.exists():
            raise FileNotFoundError(
                f"Missing Kokoro model files in {model_path.parent}. "
                "Download kokoro-v1.0.onnx and voices-v1.0.bin first."
            )
        _KOKORO_INSTANCE = Kokoro(str(model_path), str(voices_path))
    return _KOKORO_INSTANCE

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
    "roche_action": (
        116.0,
        [
            (73.42, 110.00, 146.83, 174.61, 220.00),  # Dm (driving action)
            (65.41,  98.00, 130.81, 174.61, 233.08),  # C/Bb tension
            (58.27,  87.31, 116.54, 174.61, 220.00),  # Bbmaj7
            (55.00, 110.00, 138.59, 164.81, 220.00),  # A7 (resolve to Dm)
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
    backend, voice, arg1, arg2 = VOICES[speaker.upper()]
    if backend == "kokoro":
        import soundfile as sf
        kokoro = _get_kokoro()
        samples, sr = kokoro.create(text, voice=voice, speed=float(arg2), lang=arg1)
        wav_tmp = out_path.with_suffix(".wav")
        sf.write(str(wav_tmp), samples, sr)
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", str(wav_tmp),
                "-ar", "48000", "-ac", "2",
                "-c:a", "libmp3lame", "-b:a", "192k",
                str(out_path),
            ],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True,
        )
        wav_tmp.unlink(missing_ok=True)
        return

    rate, pitch = arg1, arg2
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
            [
                "ffmpeg", "-y", "-i", str(parts[0][0]),
                "-ar", "48000", "-ac", "2",
                "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                "-c:a", "libmp3lame", "-b:a", "192k",
                str(out_mp3),
            ],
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
    nodes.append(f"{inputs}concat=n={idx}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=11[out]")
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
