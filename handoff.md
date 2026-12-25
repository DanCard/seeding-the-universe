# Session Handoff: SEEDING THE UNIVERSE

*Last updated: 2026-12-25. For the next agent / account picking up here: read `AGENTS.md`, `canon/decisions.md`, `canon/glossary.md`, and this file first.*

---

## Current Project State (`DanCard/seeding-the-universe`)

- **GitHub Repo:** `https://github.com/DanCard/seeding-the-universe` (`main`, public)
- **Predecessor R&D Archives (read-only reference):**
  - `/home/dcar/projects/terraform-venus-mars` (`master` @ `68f1306`, pushed)
  - `/home/dcar/projects/colonize-other-solar-systems`
- **All 7 Physics Scripts Verified (`physics/`):**
  - `earth_greening.py`, `mercury_rock_mars.py`, `orbital_sandbag_ring.py`, `hot_mars.py`, `ganymede_mass_accel_plan.py`, `venus_fast.py`, `interstellar_physics.py`
- **Shared Production Engine (`pipeline/`):**
  - `pipeline/audio.py` — 3-voice alternating canon cast: `EMMA` (`+8Hz` high female), `ANDREW` (male), **`NOVA`** (`AriaNeural +22Hz` ultra-high female), plus `ANA` (`AnaNeural +6Hz`) as an alternate.
  - `pipeline/keyframes.py` — local **Qwen-Image-2.1 Turbo** on Strix Halo ROCm (`/home/dcar/projects/image-generation/generate.sh`, ~27s per `1344×768` 16:9 frame; auto-archives overwritten frames).
  - `pipeline/assemble.py` — `1080p 24fps`, banners (`expansion=none`), HUDs, canon `20%` drifting / `50%` closing copyright watermarks, delimiter-safe `resolve_clip()`, auto-archives older renders to `out/archive/`.

---

## What Is Ready Right Now

1. **Master Plan:** `plans/terraforming-the-universe.md` (4-Arc Cosmic Ladder roadmap `YEAR +0 → +10¹²+`, timelines, and 7-clash Competing Priorities Matrix).
2. **Character & Action Story Bible + Outline (`stories/`):**
   - `stories/character-and-action-bible.md`: Female-led action rules (no old-men senate podiums), **The Albedo Lineage** (mother-to-daughter Rewriter descendants with ultrawhite dermal-reflector skin, steady piercing bright-blue eyes, rotating vivid bright yellow / bright red hair, `10–15 g` vascular & DNA radiation-repair edits, blue fused-Sahara-glass heirloom), plus **NOVA** (immortal ceramic-and-titanium female android partner with **smooth sinusoidal cyan optical iris glow** — `~0.5 Hz` calm, `~1.5–2 Hz` in combat).
   - `stories/series-outline.md`: Ep 0.1 *"Breach at the Sahara Gate"* (Sola), Ep 1.1 *"Shattering Vesta"* (Vela) + Ep 1.2 *"The Churn"*, Ep 2.1 *"Run the Jovian Rail"* (Lyra), Ep 3.1 *"Daughter of Sirius"* (Rhea vs. obsidian-and-gold android Echo-7).
3. **Reddit Writeup Draft (Track #2):** `plans/reddit-mars-venus-post.md` — **Title Option 1 locked**, ready to copy-paste to `r/terraforming` / `r/IsaacArthur` / `r/space`.
4. **Track #2 Explainer Video — Part 0 Built (`videos/01-solar-system/00-ai-and-the-cost-collapse/`):**
   - **Finished `127.4s` (`2:07`, `11` shots, `1080p`) Ken Burns animatic:** `videos/01-solar-system/00-ai-and-the-cost-collapse/out/00-ai-and-the-cost-collapse-20261225-101723.mp4`
   - `8/8` keyframes (`frames/ai_01.png`..`ai_08.png`) generated & visually inspected; `9/9` 3-voice VO clips (`EMMA` → `ANDREW` → `NOVA`) + `160s` `forge_cm` score bed generated.
   - **Not yet animated in Google Flow** (clips folder is empty; drop `ai_01_flow.mp4`..`ai_08_flow.mp4` into `clips/` and re-run `python3 -m pipeline.assemble videos/01-solar-system/00-ai-and-the-cost-collapse`).

---

## Immediate Next Steps for the Next Session

1. **Commit uncommitted work in `seeding-the-universe`** (if not committed yet — includes `plans/reddit-mars-venus-post.md`, `NOVA` android & sinusoidal eye-glow updates, `pipeline/audio.py` `NOVA`/`ANA` voices, and `videos/01-solar-system/00-ai-and-the-cost-collapse/`).
2. **Audition & Animate Part 0 (`00-ai-and-the-cost-collapse`):**
   - Confirm whether `NOVA` (`AriaNeural +22Hz`) sounds great or if the owner wants to tweak pitch / try `ANA` (`AnaNeural +6Hz`).
   - Use `/browser` on the newly signed-in **Google Flow** account (16:9 `720p` `8s` `x1`, `Omni 1.2 Flash` @ `24` cr or `Veo 3.1 - Lite` @ `10` cr) to animate `ai_01`..`ai_08` → save into `clips/` → re-run `python3 -m pipeline.assemble`.
3. **Build Parts 1–4 of the Mars & Venus `~2:00` Deep-Dive Explainer Series** (so their Flow clips can be reused directly inside Track #1 action episodes!):
   - `videos/01-solar-system/01-venus-shade-and-snow/` (`~2:00`, Venus L1 Shade + `92 bar` CO₂ snow + `409 m` seas)
   - `videos/01-solar-system/02-mercury-the-double-engine/` (`~2:00`, Mercury firing `12.7%` rock retrograde to move Mercury to Venus & brake Mars)
   - `videos/01-solar-system/03-vesta-and-the-sandbag-ring/` (`~2:10`, shattering dry 4 Vesta inside Mars's `8,637 km` Roche limit → `2,258 K` Sandbag Ring; **reused in Ep 1.1 *"Shattering Vesta"***)
   - `videos/01-solar-system/04-cooling-mars-and-shepherd-titan/` (`~2:00`, steam trap vs. `~335 yr` dry freeze + `~76 TW` Dry Churn & Terrace + Titan Shepherd; **reused in Ep 1.2 *"The Churn"***)
4. **Move to Track #1 (Entertaining Action Stories → Videos):**
   - Start with **Ep 0.1 (*"Breach at the Sahara Gate"*, Sola + NOVA)** or **Ep 1.1 (*"Shattering Vesta"*, Vela + NOVA)**, reusing the animated orbital/megastructure clips from Track #2!
