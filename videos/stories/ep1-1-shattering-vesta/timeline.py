"""Action Series — Arc 1, Episode 1: SHATTERING VESTA (v2 — 1.0x Native Lip-Sync & SFX Cut).

Strict 1.0x real-time cinematic pacing (~96s, zero slow-mo stretch):
  - All 6 character & dogfight action shots run at 1.0x with Google Flow native lip-synced
    dialogue + synchronized foley/SFX (`native_audio=True`).
  - All 4 megastructure spectacle shots (`vr_03`..`vr_06`) run at 1.0x with crisp <=7s VO
    mixed cleanly over each clip's own native space/impact SFX (`clip_sfx_vol=0.45`).
  - Subtle low-volume action score bed (`SCORE_VOLUME = 0.10`) sits quietly underneath.

Run from /home/dcar/projects/seeding-the-universe:
  python3 -m pipeline.audio     videos/stories/ep1-1-shattering-vesta
  python3 -m pipeline.assemble  videos/stories/ep1-1-shattering-vesta --check
  python3 -m pipeline.assemble  videos/stories/ep1-1-shattering-vesta
"""
from pipeline.assemble import Shot

SLUG = "ep1-1-shattering-vesta"
SCORE_PRESET = "roche_action"
SCORE_DURATION = 130.0
SCORE_VOLUME = 0.10  # Low-volume subtle score so native dialogue + SFX dominate

# Short <=7.0s 1.0x VO tracks ONLY for the 4 wide megastructure shots (`vr_03`..`vr_06`);
# all character dialogue is spoken on-camera with native lip sync inside the Flow clips!
DIALOGUE = [
    ("vo_v2_01_intro.mp3", [
        ("VELA", "To rebuild Mars, we towed a five-hundred-kilometer asteroid from the belt — four Vesta. Today we brake it into orbit and shatter it into a shield ring.", 0.0),
    ]),
    ("vo_v2_02_roche.mp3", [
        ("NOVA", "Eight thousand kilometers locked inside Mars's Roche limit. Two hundred twelve quintillion kilograms of rock unzipping into orbit.", 0.0),
    ]),
    ("vo_v2_03_salvo.mp3", [
        ("NOVA", "Mercury's first forty-five-kilometer-per-second salvo hits at ten degrees — caught cleanly with zero splash.", 0.0),
    ]),
    ("vo_v2_04_ring.mp3", [
        ("NOVA", "Ring holding at two thousand two hundred fifty-one Kelvin — radiating six point nine four zettawatts to space.", 0.0),
    ]),
]

TIMELINE = [
    Shot(
        "card", 3.0,
        lines=("SHATTERING VESTA",),
        subtitle="SEEDING THE UNIVERSE  ·  ACTION SERIES  ·  ARC 1, EPISODE 1  ·  YEAR +145",
        main_title=True,
        fade_in=0.35, fade_out=0.30,
        label="1. Opening Title Card",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_03", still_name="vr_03.png", vo_name="vo_v2_01_intro.mp3",
        banner_title="PROTOPLANET 4 VESTA  ·  525 KM ASTEROID",
        banner_sub="TOWED 50 YEARS FROM THE BELT TO BECOME MARS'S SHIELD RING",
        hud_lines=("MASS: 2.59 x 10^20 KG DRY ROCK", "6.0 EW BRAKING THRUSTERS"),
        hud_color="0x5CE1E6",
        clip_sfx_vol=0.42,
        fade_in=0.20, fade_out=0.15,
        label="2. Intro: 4 Vesta Approaching Mars [1x FLOW+SFX]",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sv_01_fast_talk", still_name="sv_01_fast.png",
        banner_title="4 VESTA CANYON  ·  YEAR +145",
        banner_sub="VELA — RINGWRIGHT TUG-SKIFF",
        hud_lines=("SPEED: ABOVE ESCAPE VELOCITY", "BRAKING BURN REQUIRED FOR CAPTURE"),
        hud_color="0xFFB347",
        native_audio=True,
        fade_in=0.15, fade_out=0.15,
        label="3. Vela High-Speed Cockpit [1x LIP-SYNC+SFX]",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sv_02_talk", still_name="sv_02.png",
        banner_title="STARFARER RAID  ·  COMMANDER KIRA",
        banner_sub="PRIORITY WAR: JOVIAN STAR RAIL VS. MARS RING",
        hud_lines=("TARGET: 6.0 EW FUSION ARRAYS", "NO BRAKING = VESTA ESCAPES MARS"),
        hud_color="0xFF5E5B",
        native_audio=True,
        fade_in=0.15, fade_out=0.15,
        label="4. Kira Bridge Assault Order [1x LIP-SYNC+SFX]",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sv_03_jp_talk", still_name="sv_03_jp.png",
        banner_title="NOVA  ·  STEWARD FIELD AVATAR",
        banner_sub="ALBEDO CLADE VASCULAR OVERDRIVE",
        hud_lines=("BASELINE BLACKOUT: > 6 G", "VELA LIMIT: 12 G · NOVA FRAME: 50 G"),
        hud_color="0x5CE1E6",
        native_audio=True,
        fade_in=0.15, fade_out=0.15,
        label="5. Japanese NOVA Co-Pilot [1x LIP-SYNC+SFX]",
    ),
    Shot(
        "visual", 8.0,
        clip_name="test_action_dogfight", still_name="sv_04.png",
        banner_title="EQUATORIAL FRACTURE CHASM  ·  12 G TURN",
        banner_sub="EVADING STARFARER HARPOON ASSAULT",
        hud_lines=("G-LOAD: 12.1 G (VASCULAR REINFORCED)", "TIDAL SHEAR MONOLITHS DETACHING"),
        hud_color="0xFFB347",
        native_audio=True,
        fade_in=0.12, fade_out=0.12,
        label="6. 12-G Canyon Dogfight [1x ACTION+SFX]",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sv_04b_blow_talk", still_name="sv_04b_blow.png",
        banner_title="8,000 KM CAPTURE ORBIT LOCKED",
        banner_sub="INSIDE MARS'S 8,637 KM ROCHE LIMIT",
        hud_lines=("BRAKING BURN COMPLETE", "THRUSTERS CUT -> TIDAL BREAKUP"),
        hud_color="0x57E389",
        native_audio=True,
        fade_in=0.12, fade_out=0.15,
        label="7. Vela Cuts Engines — Escape Climb [1x LIP-SYNC+SFX]",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_04", still_name="vr_04.png", vo_name="vo_v2_02_roche.mp3",
        banner_title="ROCHE DISRUPTION  ·  8,000 KM",
        banner_sub="MARS'S TIDES UNZIP 4 VESTA INTO ORBIT",
        hud_lines=("RING MASS: 2.12 x 10^20 KG DRY ROCK", "SPAN: 5,000 -> 28,000 KM (24.5x MARS)"),
        hud_color="0xFFB347",
        clip_sfx_vol=0.45,
        fade_in=0.15, fade_out=0.15,
        label="8. Vesta Shatters Into Ring [1x FLOW+SFX]",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_05", still_name="vr_05.png", vo_name="vo_v2_03_salvo.mp3",
        banner_title="FIRST SALVO  ·  45 KM/S GRAZING CAPTURE",
        banner_sub="MERCURY IRON-ROCK STREAM AT 10 DEG GRAZE",
        hud_lines=("COLUMN DENSITY: 512,000 KG/M2", "STOPS 57-M BOULDERS · ZERO SPLASH"),
        hud_color="0x5CE1E6",
        clip_sfx_vol=0.45,
        fade_in=0.15, fade_out=0.15,
        label="9. First 45 km/s Salvo Caught [1x FLOW+SFX]",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_06", still_name="vr_06.png", vo_name="vo_v2_04_ring.mp3",
        banner_title="THE SANDBAG RING IGNITES  ·  2,251 K",
        banner_sub="RADIATING 6.94 ZETTAWATTS DIRECTLY TO SPACE",
        hud_lines=("TEMP: 2,251 K (BELOW ROCK BOILING)", "500-YR MARS REBUILD BEGINS"),
        hud_color="0xFFB347",
        clip_sfx_vol=0.42,
        fade_in=0.15, fade_out=0.20,
        label="10. Blazing 2,251 K Saturn Ring [1x FLOW+SFX]",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sv_05_v2_talk", still_name="sv_05_v2.png",
        banner_title="THE ALBEDO LINEAGE  ·  YEAR +145",
        banner_sub="SOLA'S BLUE SAHARA GLASS SHARD — EARTH TO MARS",
        hud_lines=("MARS REBORN TARGET: YEAR +1,100", "NEXT: ARC 1, EP 2 — THE CHURN"),
        hud_color="0x57E389",
        native_audio=True,
        fade_in=0.20, fade_out=0.35,
        label="11. Blonde Vela & Japanese NOVA [1x LIP-SYNC]",
    ),
    Shot(
        "card", 3.5,
        lines=("MARS HAS ITS SHIELD.",),
        subtitle="NEXT: ARC 1, EPISODE 2 — THE CHURN  ·  YEAR +1,010",
        main_title=True,
        fade_in=0.35, fade_out=0.50,
        label="12. End Title Card",
    ),
    Shot(
        "card", 4.0,
        lines=("SEEDING THE UNIVERSE",),
        subtitle="ACTION SERIES  ·  ARC 1, EPISODE 1: SHATTERING VESTA  ·  CREATED WITH GEMINI NEON\n\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
        fade_in=0.40, fade_out=0.70,
        label="13. Closing Credit Card",
    ),
]
