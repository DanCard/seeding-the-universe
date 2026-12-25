#!/usr/bin/env python3
"""Local keyframe generator wrapper (Qwen-Image-2.1 Turbo on Strix Halo ROCm).

Reads KEYFRAME_PROMPTS: dict[str, tuple[int, str]] from an episode's timeline.py
and generates 16:9 keyframes into <episode_dir>/frames/<shot_id>.png, archiving
any superseded frame into frames/archive/.

Usage:
  python3 -m pipeline.keyframes videos/01-solar-system/<slug>
  python3 -m pipeline.keyframes videos/01-solar-system/<slug> --shots s01 s04
"""
from __future__ import annotations

import argparse
from datetime import datetime
import importlib.util
import shutil
import subprocess
from pathlib import Path

GEN_SCRIPT = Path("/home/dcar/projects/image-generation/generate.sh")


def _load_timeline(episode_dir: Path):
    tl_path = episode_dir / "timeline.py"
    if not tl_path.exists():
        raise FileNotFoundError(f"Missing {tl_path}")
    spec = importlib.util.spec_from_file_location("episode_timeline", tl_path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


def archive_if_exists(path: Path) -> None:
    if not path.exists():
        return
    arch = path.parent / "archive"
    arch.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    dest = arch / f"{path.stem}_{ts}{path.suffix}"
    shutil.move(str(path), str(dest))
    print(f"  Archived previous frame -> frames/archive/{dest.name}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate 16:9 keyframes via local Qwen-Image-2.1 Turbo.")
    parser.add_argument("episode_dir", type=Path, help="Episode directory containing timeline.py")
    parser.add_argument("--shots", nargs="*", help="Specific shot IDs to generate (default: all missing).")
    parser.add_argument("--force", action="store_true", help="Regenerate existing frames (archiving old ones).")
    parser.add_argument("--width", type=int, default=1344)
    parser.add_argument("--height", type=int, default=768)
    args = parser.parse_args()

    if not GEN_SCRIPT.exists():
        raise SystemExit(f"Missing local generator script: {GEN_SCRIPT}")

    ep_dir = args.episode_dir.resolve()
    mod = _load_timeline(ep_dir)
    prompts: dict[str, tuple[int, str]] = getattr(mod, "KEYFRAME_PROMPTS", {})
    frames_dir = ep_dir / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)

    targets = args.shots if args.shots else list(prompts.keys())
    for sid in targets:
        if sid not in prompts:
            raise SystemExit(f"Unknown shot '{sid}'. Valid: {', '.join(prompts)}")
        out_png = frames_dir / f"{sid}.png"
        existing = [frames_dir / f"{sid}{ext}" for ext in (".png", ".jpg", ".jpeg", ".webp") if (frames_dir / f"{sid}{ext}").exists()]
        if existing and not args.force and not args.shots:
            print(f"  [skip] {sid} already exists ({existing[0].name})")
            continue
        for old in existing:
            archive_if_exists(old)
        seed, prompt = prompts[sid]
        print(f"\n=== Generating {sid} ({args.width}x{args.height}, seed={seed}) ===", flush=True)
        subprocess.run(
            [str(GEN_SCRIPT), prompt, "-W", str(args.width), "-H", str(args.height), "--seed", str(seed), "-o", str(out_png)],
            check=True,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
