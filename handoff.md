# Session Handoff: SEEDING THE UNIVERSE

*Last updated: 2026-12-29 ~08:25 PT. Next agent/account: read `AGENTS.md`, `canon/decisions.md`, `canon/glossary.md`, then this file.*

---

## 1. Repo State

- **GitHub:** `https://github.com/DanCard/seeding-the-universe` (`main`, public) — Action Series Ep 1.1 *"Shattering Vesta"* & reusable character reference sheets committed on `main`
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
6. **Part 1 is now fully animated (8/8 Flow clips):** `vs_05`–`vs_08` were already generated in the Flow project; downloaded, filed, and assembled (`…-20261225-130127.mp4`).
7. **Keyframe review + `cm_08` v3:** checked `me_07`, `vr_04`, `cm_05`, `cm_08`; rewrote & regenerated `cm_08` (seed `1941`).
8. **Local MiniMax-H3 pilot on `cm_05`:** tested pinned start+end frame recipe (7.7 min, 896×512, 5.2s) and assembled into Part 4 for owner comparison.
9. **Exact-scale `cm_08` v5:** composited Earth (`388 px`), Venus (`368 px` = `95%` of Earth, alien continents + copper Mercury `1.31×` Moon), and rebuilt Mars (`240 px` = `61.8%` of Earth).
10. **Fusion-Compressed Arc I Timeline (owner approved, 2026-12-25):**
    - Early compact D–D / D–³He fusion unlocks outer-system construction centuries sooner (fusion **Jupiter Dippers**, Galilean moon miners, Mars `76 TW` Dry Churn).
    - **Venus seas by `YEAR +450`** (`+100 → +450`, 1,100 yr earlier); **The Wedding (Mercury capture) by `YEAR +700`** (`87.0%` mass, `2,264 km`, `0.86°` eclipses).
    - **Phase 0 Vesta (`YEAR +100 → +150`)** + **500-yr Unmaking (`YEAR +150 → +650`)** via `11.3 ZW` Mercury Forge (`13.0%` rock) + wider `5,000 → 28,000 km` Sandbag Ring (`24.5×` Mars area, `6.94 ZW` @ `2,251 K`, `T_Mars = 2,358 K`).
    - **Mars Reborn by `YEAR +1,100`** (`3,940 km`, `0.420 g`, `1.200 AU`, `45%` ocean, 750 yr earlier); **Shepherd Titan `YEAR +750 → +2,550`**.
    - Updated `physics/`, `canon/`, `stories/`, `plans/`, all 5 episode `script.md` + `timeline.py` + 17 affected VO MP3s (old MP3s archived in `audio/archive/`), and re-assembled Parts 0–4.
    - Added technical reference note: `notes/fusion-timeline-compression.md`.
11. **All 5 Arc I Explainers LIVE on YouTube (`@DanielCardenas1`, `PLBguLDoy4guQ`):**
    - Animated Parts 2–4 in Google Flow (Parts 0–3 8/8 Flow; Part 4 7/8 Flow + exact-scale `cm_08.png` zoom-in), generated custom `1280×720` thumbnails for all 5 parts, published all 5 Public with zero copyright notices, and cross-linked Part 0 ↔ Part 4.
    - Added short 5-bullet Reddit post to `plans/reddit-mars-venus-post.md` and submitted to `r/IsaacArthur` (awaiting moderator approval as of 2026-12-26 ~14:09 PT).
12. **Track #1 Action Pilot Built — Action Series Arc 1, Episode 1: *"Shattering Vesta"* (`YEAR +145`, Vela + NOVA vs. Kira):**
    - Separated the two parallel video series cleanly on disk: **Documentary / Physics Explainers** remain in `videos/01-solar-system/00-..04-` (Parts 0–4), while **Action Story Series** episodes live under `videos/stories/` (`ep1-1-shattering-vesta`, etc.) with clear on-screen labeling (`ACTION SERIES · ARC 1, EPISODE 1`).
    - Created 3 reusable 3-view live-action **Character Reference Sheets** in `stories/references/` via Nano Banana: `vela_ref.png` (ultrawhite skin, bright crimson-red hair, steady electric-blue eyes, charcoal-titanium EVA rig, blue Sahara-glass shard), `nova_ref.png` (matte-white ceramic & titanium female android, glowing cyan irises), and `kira_ref.png` (Starfarer strike commander rival in deep-navy/crimson armor).
    - Fixed stale `YEAR +395` → `YEAR +145` for Vela in `stories/character-and-action-bible.md`.
    - Added `"KIRA"` (`kokoro: bf_emma`, `en-gb`, `1.04`) and kinetic `"roche_action"` (`116 BPM`, Dm) score preset to `pipeline/audio.py`.
    - Built self-contained `videos/stories/ep1-1-shattering-vesta/` (`script.md`, `timeline.py`, 5 reference-locked action keyframes `sv_01`–`sv_05`, 4 reused Explainer Part 3 Flow clips `vr_03`–`vr_06`, 10 multi-character dialogue VO MP3s + `score_bed.wav`), opening with an animated Vesta context intro (`vr_03_flow.mp4` + Vela VO explaining what 4 Vesta is and why we're shattering it around Mars) before cutting into the Roche-limit raid.
13. **Action Series v2 Native-AV Rebuild & Canon Alignment (2026-12-26):**
    - Updated `canon/decisions.md`, `stories/character-and-action-bible.md`, and `pipeline/audio.py` per owner approval: blonde (vivid bright golden-yellow hair, ultrawhite skin, bright blue eyes) lead in Ep 1.1 (`vela_ref.png`); sleek Japanese facial aesthetic for `NOVA` (`nova_ref.png`, old Western ref archived in `stories/references/archive/`) matching her Japanese-English voice; `SOLA`/`LYRA` switched to clean native English (`kokoro: af_bella`) so voice strictly matches on-screen appearance.
    - Upgraded `pipeline/assemble.py` with `Shot.native_audio=True` (strict 1.0× real-time playback, zero slow-mo stretch, preserves Flow's 48 kHz lip-synced dialogue & SFX normalized via `loudnorm` + `aresample=48000`), `Shot.clip_sfx_vol` (mixes native clip SFX under short VO on wide spectacle shots), and configurable `SCORE_VOLUME` (`0.10` low-volume background music).
    - Rebuilt Ep 1.1 *"Shattering Vesta"* into a tight **`93.4s` (`13` shots, `10/10` full-motion 1.0× Google Flow)** native lip-sync + SFX cut: generated 4 new high-speed banking/action keyframes (`sv_01_fast.png`, `sv_03_jp.png`, `sv_04b_blow.png`, `sv_05_v2.png`) locally via Qwen-Image-2.1 Turbo and animated 5 native-dialogue **Omni 1.2 Flash** clips (`120 credits` → **`762` credits remaining** on `cardenas.kin@gmail.com`) with airtight orbital-braking physics dialogue + `test_action_dogfight_flow.mp4` + 4 reused Explainer Part 3 clips at 1.0× with native SFX. Assembled `out/ep1-1-shattering-vesta-20261226-191607.mp4` (all superseded clips, VO, and renders archived cleanly in `archive/`).
14. **Physics Exploration Note Added (`notes/giant-planet-atmospheres-and-fusion-waste.md`, 2026-12-27):**
    - Documented giant-planet atmospheric megastructures (CNT/graphene cylinders, Shellworlds around Saturn/Uranus/Neptune/Jupiter, heated-$\text{H}_2$ aerostats), retrograde orbital braking vs. Venus $\text{CO}_2$ Bosch carbon surplus on Mars (`~7.0 × 10¹⁹ kg` free C = `~163 m` globally), cryogenic frozen-gas engineering ($\text{CH}_4$, $\text{H}_2\text{O}$/Pykrete, $\text{NH}_3$, $\text{CO}_2$, $\text{N}_2/\text{O}_2$, $\text{H}_2$), polymerizing $\text{CH}_4$ / Venus $\text{CO}_2$ + $\text{H}_2$ into HDPE/UHMWPE for Mars-orbit habitats, skyhooks, and radiation shielding (`389 kg` polyethylene per tonne of Mars ocean water), and fusion waste products (Helium-4 ash, neutron-activated walls, and waste heat).
15. **Arc II, Part 0 Docu-Story Drafted — *"The Space Gate Highway"* (`2026-12-28`):**
    - Verified multi-tier Space Gate physics in `physics/space_gate_highway.py`: `210 km` Earth Feeder Gate (`10 g` crewed `6.42 km/s` in `65.4 s` → Jupiter in `2.08 yr`; `100 g` unmanned express cargo `20.29 km/s` in `20.7 s` → Jupiter in `6.8 mo`, Uranus in `2.31 yr`), `1,000 km` Jovian Mega-Gate at `1.5 R_J` (`10 g` crew, `100 g` cargo, `1,000 g` AI seeds), `98–99%` giant-planet atmospheric energy storage (`C, H, N, O, S`: all-carbon supercapacitors, counter-rotating CNT/UHMWPE compulsator flywheels, CNT-jacketed SMES, organic proton/sulfur flow batteries, `92–97%` regenerative catch recovery), and bidirectional momentum/tether balance.
    - Created `videos/02-interstellar/00-the-space-gate-highway/script.md` and `timeline.py` (8 visual shots + 3 cards, permanent cast `LYRA`/`VIKTOR`/`ARTHUR`/`NOVA`/`RYAN`, teasing the follow-up Space-Gate Crisis action episode). Ready to generate local keyframes, VO, and Ken Burns animatic on owner approval.
16. **Mercury Two-Stage Orbital Accelerator Canon Upgrade (`2026-12-29`, owner approved):**
    - Audited an `r/terraforming` physics critique of Mercury's `11.3 ZW` Solar Forge (`plans/reddit-reply-mercury-forge.md`). Confirmed the Forge is an orbital partial Dyson swarm (`~0.01%` Dyson sphere, `4.15 × 10¹⁸ m²`, `0.000013%` of Mercury's mass at `10 g/m²`) and that vacuum sunshades/poles/nightside negate `400 °C` solar heating, **while discovering** that dumping `5%` waste heat from `11.3 ZW` directly on Mercury's crust would melt the surface (`7.56 MW/m²` → `3,398 K`).
    - Added Section 6 to `physics/mercury_rock_mars.py` verifying the **Two-Stage Orbital Accelerator** fix: Stage 1 surface lift to `v_esc = 4.25 km/s` (`0.22%` of Forge power = `24.6 EW`, `5%` waste flux `16.4 kW/m²` / `733 K`), Stage 2 `3,000 → 20,000 km` orbital accelerator & `1,500 K` radiator ring (`16.4×` Mercury area vs. `13.2×` needed) coupling `100%` of the `2.48 × 10¹⁷ N` recoil thrust back to Mercury via gravity/tethers (`4.06 × 10¹⁸ kg` = `0.0012%` of Mercury). Recorded in `canon/decisions.md`, `canon/glossary.md`, and `notes/mercury-forge-thermal-physics.md` (including gravity-tether mechanics, firing-cadence $T^4$ tradeoffs, surface-radiator view-factor limits, and core heat-sink binding-energy proof).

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
| `KIRA` | Starfarer strike commander (Ep 1.1 rival) | kokoro | `bf_emma`, `en-gb`, speed 1.04 |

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
| 0 | `00-ai-and-the-cost-collapse` | `…-20261225-155029.mp4` | 127.2s | ✅ **8/8 Flow** · 🌐 **LIVE YouTube** (`youtu.be/ZGP-38DxntI`) |
| 1 | `01-venus-shade-and-snow` | `…-20261225-155101.mp4` | 139.4s | ✅ **8/8 Flow** · 🌐 **LIVE YouTube** (`youtu.be/6sWnevjUhYQ`) |
| 2 | `02-mercury-the-double-engine` | `…-20261226-094356.mp4` | 139.7s | ✅ **8/8 Flow** · 🌐 **LIVE YouTube** (`youtu.be/qCNYNRuNxho`) |
| 3 | `03-vesta-and-the-sandbag-ring` | `…-20261226-101457.mp4` | 156.3s | ✅ **8/8 Flow** · 🌐 **LIVE YouTube** (`youtu.be/mnoj4jZu814`) |
| 4 | `04-cooling-mars-and-shepherd-titan` | `…-20261226-103357.mp4` | 154.6s | ✅ **7/8 Flow** + exact-scale `cm_08` · 🌐 **LIVE YouTube** (`youtu.be/8p_nSQCDG7w`) |

### Action Story Series (`videos/stories/`)

| Episode | Folder | Latest render (`out/`) | Length | Visuals |
| :-: | :--- | :--- | :-: | :--- |
| Arc 1, Ep 1 | `ep1-1-shattering-vesta` | `…-20261226-191607.mp4` | 93.4s | ✅ **10/10 1.0× Flow** (6 native lip-sync/action + SFX · 4 reused Pt 3 + SFX) |

- Older renders are in each `out/archive/`; replaced keyframes are in `frames/archive/`
- **Keyframes checked (12:20–14:44 PT):** `me_07`, `vr_04`, `cm_05` approved as-is
  - `cm_08` v5 composited at exact physical scale (`Earth 388 px = 100%`, `Venus 368 px = 95%` with alien continents + copper Mercury `1.31×` Moon, rebuilt `Mars 240 px = 61.8%` with blue ocean + green coasts + red highlands); earlier versions archived in `frames/archive/`
  - Part 4 re-assembled with the new `cm_08` (`…-20261225-144406.mp4`)
- Part 3 is reused in Track #1 Ep 1.1 *"Shattering Vesta"*; Part 4 in Ep 1.2 *"The Churn"*

---

## 5. Google Flow Workflow

- **Active Flow Account (2026-12-26):** `cardenas.kin@gmail.com` (**762 credits remaining** after Ep 1.1's initial clips, 2 native-AV test clips, and 5 v2 native-dialogue clips = 288 credits). Previous account `daniecarde55@gmail.com` (PRO, `/u/2/`, visible watermark off; credits reset Jan 8 at 8:58 PM) still has **90 credits** remaining.
- **Settings:** Video → Frames (start frame), 16:9, 720p, 8s, x1, **Omni 1.2 Flash** (24 credits per clip)
  - Fallback: **Veo 3.1 - Lite** (10 credits per clip)
- **Upload note:** browser subagents launched from this repo have workspace root `/home/dcar/projects/seeding-the-universe` and can upload frames directly from `videos/01-solar-system/<ep>/frames/` (no staging copy into `../terraform-venus-mars` needed anymore; clean up/archive old `tmp_part0_frames/` and `tmp_part1_frames/` in `../terraform-venus-mars/neon/out/` when convenient).
- **Downloads:** Chrome saves to the drop-box `videos/clips/`. Then:
  1. Move each file into `<episode>/clips/`
  2. Rename to `<shot>_flow.mp4`
  3. Match files by the UUID suffix in the name (one file once came down as just `i.mp4`)
- **Part 1 Flow project:** `https://flow.google.com/u/2/project/1d67ee20-b0e0-49c4-a152-cf0383368c98` (all 8 clips complete & downloaded).
- **Part 2 Flow project:** `https://flow.google.com/u/2/project/2f2e3d65-b254-4813-9371-ff9774049f50` (all 8 clips complete & downloaded, 0 errors/rerolls).
- **Part 3 Flow project:** `https://flow.google.com/u/2/project/1aa13728-f2ec-4c55-967a-a327668b74a6` (all 8 clips complete & downloaded via DevTools network capture, 0 errors/rerolls).
- **Part 4 Flow project:** `https://flow.google.com/u/2/project/cd6c55ec-d365-4e34-b440-a1d466612408` (all 8 clips complete & downloaded via DevTools network capture, 0 errors/rerolls; `cm_08_flow.mp4` archived because Omni morphed Venus & Mars into Earth continents mid-clip).
- **Action Series Ep 1.1 (*"Shattering Vesta"*) Flow project:** `https://flow.google.com/project/4fec2394-d6ca-482d-8b00-3d111ab75633` (`cardenas.kin@gmail.com`, `sv_01`–`sv_05` complete & downloaded on Omni 1.2 Flash, 0 errors/rerolls).

---

## 5b. Local Video Pilot (MiniMax-H3, 2026-12-25)

- Server: `../orn/start_comfy.sh` (ComfyUI @ `127.0.0.1:8188`); generator: `../misc/h3-minimax/probe_comfy.py`
- **v1** (`--image` only, busy prompt): 11.2 min / 5.2s @ 896x512. Good for ~2.5s, then streams balloon into foam. Archived: `04-…/clips/archive/cm_05_h3_v1_unanchored.mp4`
- **v2** (`--image F --last-image F` = same keyframe, calm "nearly still, thin streams" prompt, seed 1851): **7.7 min**, stable and faithful to the keyframe, subtle motion. In use as `cm_05_h3.mp4`
- **Recipe for batch:** pin first+last frame to the keyframe, calm low-motion prompt, 896x512, 4 steps. Caveat: 5.2s clip is slowed ~3x to fill a ~16s shot; consider 8s (192 frames) renders
- Owner to judge the v2 clip in context before batching Parts 2–4 overnight

---

## 6. Uncommitted Changes

- None — clean working tree on `main` (local-only gitignored assets `clips/`, `score_bed.wav`, `out/*.mp4`, `archive/` stay in place on disk).

## 7. Next Steps (in order)

1. **Watch & publish Action Series Ep 1.1 v2 (`videos/stories/ep1-1-shattering-vesta/out/ep1-1-shattering-vesta-20261226-191607.mp4`):**
   - Full `10/10` 1.0× Google Flow native lip-sync + SFX 1080p master (`93.4s`). Ready for review, custom `1280×720` thumbnail, and YouTube upload (new playlist: *Seeding the Universe — Action Series*).
2. **Monitor `r/IsaacArthur` post**; once live, reply to physics feedback and cross-post to `r/terraforming` / `r/worldbuilding`.
3. **Next Track #1 action episodes** (`stories/series-outline.md`):
   - **Ep 0.1 *"Breach at the Sahara Gate"*** (`YEAR +45`, Sola + NOVA — reuses `nova_ref.png`, adds `sola_ref.png` + `vespera_ref.png`).
   - **Ep 1.2 *"The Churn"*** (`YEAR +1,010`, Vela's descendant + NOVA — reuses Part 4 Flow clips + `nova_ref.png`).
4. **Arc II (*The Star Rail*) explainers / episodes** (Jovian Rail, Alpha Centauri Rail, Spear Ships).

---

## 8. Reference

- **Plans & writing:**
  - Master plan: `plans/terraforming-the-universe.md`
  - Reddit post (title locked): `plans/reddit-mars-venus-post.md`
  - Stories: `stories/character-and-action-bible.md`, `stories/series-outline.md`
  - Technical notes: `notes/fusion-timeline-compression.md`, `notes/giant-planet-atmospheres-and-fusion-waste.md`, `notes/mercury-forge-thermal-physics.md`
  - YouTube publishing kit (Parts 0–1 metadata + thumbnails): `videos/01-solar-system/youtube-publishing.md`
- **Physics scripts:** `physics/` (`earth_greening`, `mercury_rock_mars`, `orbital_sandbag_ring`, `hot_mars`, `ganymede_mass_accel_plan`, `venus_fast`, `interstellar_physics`)
- **Pipeline commands** (run from the repo root):
  - Keyframes: `python3 -m pipeline.keyframes <ep> [--shots ID ...] [--force]`
    - Uses local Qwen-Image-2.1 Turbo, about 30s per frame
  - Audio: `python3 -m pipeline.audio <ep> [--only vo_xx.mp3] [--score-only]`
  - Assemble: `python3 -m pipeline.assemble <ep>`
    - Prefers `clips/<shot>_flow.mp4`; otherwise uses a Ken Burns still. Burns in the canon watermarks.
- **Local video fallback:** MiniMax-H3 via ComfyUI (`/home/dcar/projects/orn/start_comfy.sh`), about 13–39 min per clip
