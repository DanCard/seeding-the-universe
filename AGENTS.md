# Rules for AI Agents Working in `seeding-the-universe`

## At the Start of Every Session
1. Read `canon/decisions.md`. It is the owner's single source of truth across all three Cosmic Ladder arcs. Never contradict it.
2. Read `canon/glossary.md` and use its exact names.
3. Read `handoff.md` (at repo root) for latest session state and active videos.

## Clean Architecture Rules (No Agent-Folder Split)
- Organize by **purpose**, not by AI agent:
  - `canon/` — official decisions & glossary (**never edit without the owner's explicit approval in the current conversation**).
  - `physics/` — runnable, self-contained Python scripts backing every big number. Every physics claim in a video must be verified by a script here.
  - `pipeline/` — shared reusable audio, keyframe, and video-assembly engine. **Do not copy-paste 600-line assemblers into individual episodes**; keep episode definitions concise (`script.md` + `timeline.py`) and import from `pipeline/`.
  - `videos/<arc>/<slug>/` — one self-contained folder per video (`script.md`, `timeline.py`, `frames/`, `audio/`, `clips/`, `out/`).
- Predecessor repos (`../terraform-venus-mars` and `../colonize-other-solar-systems`) are read-only reference archives.

## Production & Media Rules (Owner's Canon)
- **Realistic physics:** Every big number is backed by a script; flag physical trade-offs and errors openly.
- **Narration voices (character-specific permanent cast, 2026-12-25):** Every recurring character owns a permanent voice in `pipeline/audio.py` (Kokoro-82M local + `edge-tts`): `NOVA` (`kokoro: jf_alpha`, `en-us`), `SOLA`/`LYRA` (`zh-CN-XiaoxiaoNeural`), `VELA`/`RHEA` (`kokoro: af_sky`, `en-us`), `ARTHUR` (`kokoro: bm_george`, `en-gb`), `VIKTOR` (`pl-PL-MarekNeural`), and `RYAN` (`en-GB-RyanNeural`).
- **Never delete superseded assets:** Always move superseded renders, clips, keyframes, and audio auditions into `archive/` rather than deleting them.
- **Video watermark (owner's rule, 2026-12-12):**
  - Every visual shot carries a small, slowly moving `"© Daniel Cardenas"` watermark at **20% opacity (80% transparent)** with a **different start position and drift direction on each shot**.
  - Text-only cards carry **exactly ONE** slowly moving 20%-opaque `"© 2026 Daniel Cardenas · All rights reserved"` notice.
  - Closing credit cards print their own static copyright line at **50% opacity** and get no duplicate moving watermark.
  - Burned in at assembly time only by `pipeline/assemble.py` — **never regenerate a clip because of a watermark.**
- **Never overwrite renders, clips, or superseded frames:**
  - Every rendered MP4 gets a timestamped filename (`<slug>-YYYYMMDD-HHMMSS.mp4`), and older renders move to `out/archive/`.
  - Superseded clips and keyframes move to `clips/archive/` and `frames/archive/` rather than being deleted.
- **Image & video engines:**
  - Prefer **Google Flow** for animated video clips (local MiniMax-H3 via ComfyUI as free offline backup).
  - Local keyframes: **Qwen-Image-2.1 Turbo** (`/home/dcar/projects/image-generation/generate.sh`, ~27s per 16:9 frame) or **MiniMax-H3-Image** (`4K`) alongside Nano Banana.
- **Never overwrite existing Google Docs:** Always create a new Google Doc for updated drafts.

## At the End of a Session
- Update `handoff.md` with what changed, which files were created/updated, and next steps.
- Record any newly approved owner decisions in `canon/decisions.md` with the date.
- Suggest a git commit message; **never commit unless the owner explicitly asks**.
