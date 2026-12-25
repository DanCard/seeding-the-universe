# Session Handoff: SEEDING THE UNIVERSE

*Last updated: 2026-12-25 ~12:00 PT. Next agent/account: read `AGENTS.md`, `canon/decisions.md`, `canon/glossary.md`, then this file.*

---

## 1. Repo State

- **GitHub:** `https://github.com/DanCard/seeding-the-universe` (`main`, public)
- **Commits:**
  - `7b7ad61` — on `origin/main`
  - `e50311a` — **local only, not pushed** (Reddit writeup, NOVA canon, Part 0 episode)
  - **Lots of uncommitted work** (see §6). Commit only when the owner asks.
- **Read-only predecessor repos:** `../terraform-venus-mars` (`master` @ `68f1306`), `../colonize-other-solar-systems`

---

## 2. What Changed This Session

1. **Permanent voice cast per character** (canon, 2026-12-25). Rotating narrators are retired.
   - Recorded in `canon/decisions.md`, `AGENTS.md`, `stories/character-and-action-bible.md`
2. **`pipeline/audio.py` rewritten:**
   - Two backends: local **Kokoro-82M** (`kokoro-onnx`) and **`edge-tts`**
   - Auto re-runs itself under `.venv/bin/python` when system Python lacks `kokoro_onnx`
   - Adds repo root to `sys.path` (so `timeline.py` can import `pipeline.assemble`)
   - EBU R128 loudness normalization (`loudnorm I=-16`) on every VO clip
   - Legacy names (`EMMA`, `ANDREW`, `BRIAN`, `ANA`) still resolve, mapped onto the new cast
3. **New rule:** never delete superseded assets; move them into `archive/` (added to `AGENTS.md` + canon)
4. **Part 0 is fully animated** (8/8 Google Flow clips)
5. **Parts 1–4 written and built** as Ken Burns animatics (`script.md` + `timeline.py` + 8 keyframes + 9 VO clips + score bed each)
6. **Part 1 is partly animated:** 4 of 8 Flow clips done

---

## 3. Voice Cast (`pipeline/audio.py` → `VOICES`)

| Character | Role | Backend | Voice |
| :--- | :--- | :--- | :--- |
| `NOVA` | Female android (all eras) | kokoro | `jf_alpha`, `en-us`, speed 1.02 |
| `SOLA` / `LYRA` | Albedo Lineage, yellow hair | edge | `zh-CN-XiaoxiaoNeural` |
| `VELA` / `RHEA` | Albedo Lineage, red hair | kokoro | `af_sky`, `en-us`, speed 1.02 |
| `ARTHUR` | British chief orbital physicist | kokoro | `bm_george`, `en-gb` |
| `VIKTOR` | Slavic chief industrial / mass-driver engineer | edge | `pl-PL-MarekNeural` |
| `RYAN` | Modern British flight director | edge | `en-GB-RyanNeural` |

**Environment setup (already done on `bosgame`):**
- `.venv/` (gitignored) holds `kokoro-onnx`, `soundfile`, `numpy`, `edge-tts`
- Model files live in `~/.cache/kokoro-onnx/` (`kokoro-v1.0.onnx`, `voices-v1.0.bin`)

**TTS gotchas:**
- `ru-RU-DmitryNeural` refuses English text and writes a 0-byte file. Don't use it.
- Edge Slavic voices stumble on hyphenated words ("Earth-built"). Write `VIKTOR` lines without hyphens.

**Audition clips (archived, not deleted)** are in `videos/01-solar-system/00-ai-and-the-cost-collapse/archive/`:
- `audition-edge-tts-v1/`
- `audition-kokoro-v2/`
- `audition-male-v1/`
- `audition-male-failed/`
- `audio-v1-edge-tts/` (the old Part 0 VO)

---

## 4. Video Status: Mars & Venus Explainer Series (`videos/01-solar-system/`)

| Part | Folder | Latest render (`out/`) | Length | Visuals |
| :-: | :--- | :--- | :-: | :--- |
| 0 | `00-ai-and-the-cost-collapse` | `…-20261225-114138.mp4` | 124.4s | ✅ **8/8 Flow clips** |
| 1 | `01-venus-shade-and-snow` | `…-20261225-113049.mp4` | ~2:10 | 🟡 **4/8 Flow clips** in `clips/` (`vs_01`–`vs_04`); needs re-assembly |
| 2 | `02-mercury-the-double-engine` | `…-20261225-115029.mp4` | 140.4s | Stills only (`me_07` regenerated) |
| 3 | `03-vesta-and-the-sandbag-ring` | `…-20261225-115137.mp4` | ~2:20 | Stills only (`vr_04` regenerated) |
| 4 | `04-cooling-mars-and-shepherd-titan` | `…-20261225-115325.mp4` | 151.0s | Stills only (`cm_05`, `cm_08` regenerated) |

- Older renders are in each `out/archive/`; replaced keyframes are in `frames/archive/`
- **Still to check visually:** the 4 regenerated keyframes (`me_07`, `vr_04`, `cm_05`, `cm_08`) haven't been viewed yet
  - `vr_04` should show Vesta breaking apart with Mars intact
  - `cm_08` should show Mars blue and green (terraformed), not red
- Part 3 is reused in Track #1 Ep 1.1 *"Shattering Vesta"*; Part 4 in Ep 1.2 *"The Churn"*

---

## 5. Google Flow Workflow

- **Account:** `daniecarde55@gmail.com` (PRO, `/u/2/`); visible watermark off; credits reset Jan 8
- **Credits:** started at 1,050 → 858 after Part 0 → **about 762 after the 4 Part 1 clips** (check the real balance)
- **Settings:** Video → Frames (start frame), 16:9, 720p, 8s, x1, **Omni 1.2 Flash** (24 credits per clip)
  - Fallback: **Veo 3.1 - Lite** (10 credits per clip)
- **Upload restriction:** the browser agent can only upload files inside its workspace root (`/home/dcar/projects/terraform-venus-mars`)
  - Copy frames (no symlinks) into `../terraform-venus-mars/neon/out/tmp_partN_frames/` first
  - Already staged there: `tmp_part0_frames/` and `tmp_part1_frames/`
  - ⚠️ These staging folders are **not gitignored** in that repo. Don't commit them; archive them when done.
- **Downloads:** Chrome saves to the drop-box `videos/clips/`. Then:
  1. Move each file into `<episode>/clips/`
  2. Rename to `<shot>_flow.mp4`
  3. Match files by the UUID suffix in the name (one file once came down as just `i.mp4`)
- **Browser agent** (`Flow Credit Checker`, id `4b1e7c8a-…`) **stopped**: it hit HTTP 429 *"Individual quota reached"* at ~11:51 PT, resetting ~12:32 PT
  - Part 1 clips `vs_05`–`vs_08` were **not finished**
  - Motion prompts for all 8 Part 1 shots are in that agent's transcript (the message sent ~11:42 PT)
  - The visual brief for each shot is also in `01-venus-shade-and-snow/script.md`

---

## 6. Uncommitted Changes

- **Modified:**
  - `AGENTS.md`
  - `canon/decisions.md`
  - `handoff.md`
  - `pipeline/audio.py`
  - `stories/character-and-action-bible.md`
  - Part 0 `script.md`, `timeline.py`, and `audio/vo_*.mp3`
- **New:** the `videos/01-solar-system/01-…` through `04-…` episode folders (`script.md`, `timeline.py`, `frames/`, `audio/`)
- **Ignored by git:** `*.mp4`, `*.wav`, `archive/`, `.venv/`

**Suggested commit message** (owner must ask first):
```
neon: lock character voice cast (Kokoro + edge-tts), animate Part 0, build Parts 1-4 explainers
```

---

## 7. Next Steps (in order)

1. **Finish Part 1 in Flow** (after the quota resets at ~12:32 PT, or with another account)
   - Animate `vs_05`–`vs_08` from `../terraform-venus-mars/neon/out/tmp_part1_frames/`
   - Move the clips into `01-venus-shade-and-snow/clips/`
   - Run `python3 -m pipeline.assemble videos/01-solar-system/01-venus-shade-and-snow`
   - Until then, the assembler can already use the 4 finished clips (missing shots fall back to Ken Burns stills)
2. **View the 4 regenerated keyframes** (§4). Fix and regenerate any that are wrong before spending Flow credits on them:
   - `python3 -m pipeline.keyframes <ep> --shots <id> --force`
3. **Animate Parts 2–4 in Flow:** 24 clips × 24 credits = 576 credits
   - About 762 credits are left, so this fits, but it's tight
   - Option: use Veo 3.1 - Lite or local MiniMax-H3 for some shots
4. **Owner review:** the owner should watch the renders and listen to the new cast. Ask for feedback on the voices and pacing.
5. **Commit / push** when the owner asks (`e50311a` still needs pushing too).
6. **Track #1 action episodes:** Ep 0.1 *"Breach at the Sahara Gate"* (Sola + NOVA) and Ep 1.1 *"Shattering Vesta"* (Vela + NOVA), reusing the Flow clips from Track #2.

---

## 8. Reference

- **Plans & writing:**
  - Master plan: `plans/terraforming-the-universe.md`
  - Reddit post (title locked): `plans/reddit-mars-venus-post.md`
  - Stories: `stories/character-and-action-bible.md`, `stories/series-outline.md`
- **Physics scripts:** `physics/` (`earth_greening`, `mercury_rock_mars`, `orbital_sandbag_ring`, `hot_mars`, `ganymede_mass_accel_plan`, `venus_fast`, `interstellar_physics`)
- **Pipeline commands** (run from the repo root):
  - Keyframes: `python3 -m pipeline.keyframes <ep> [--shots ID ...] [--force]`
    - Uses local Qwen-Image-2.1 Turbo, about 30s per frame
  - Audio: `python3 -m pipeline.audio <ep> [--only vo_xx.mp3] [--score-only]`
  - Assemble: `python3 -m pipeline.assemble <ep>`
    - Prefers `clips/<shot>_flow.mp4`; otherwise uses a Ken Burns still. Burns in the canon watermarks.
- **Local video fallback:** MiniMax-H3 via ComfyUI (`/home/dcar/projects/orn/start_comfy.sh`), about 13–39 min per clip
