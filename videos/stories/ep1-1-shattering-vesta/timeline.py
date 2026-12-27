"""Action Series — Arc 1, Episode 1: SHATTERING VESTA (YEAR +145).

Self-contained action episode: opens by introducing protoplanet 4 Vesta (525 km asteroid
towed 50 years from the Asteroid Belt to shatter into Mars's protective Sandbag Ring), then
cuts straight into Vela & NOVA's Roche-limit clash against Starfarer commander Kira.

Reuses 4 animated megastructure Google Flow clips from Explainer Part 3 (`vr_03`, `vr_04`, `vr_05`, `vr_06`)
intercut with 5 reference-locked character & dogfight action shots (`sv_01`..`sv_05`).

Run from /home/dcar/projects/seeding-the-universe:
  python3 -m pipeline.audio     videos/stories/ep1-1-shattering-vesta
  python3 -m pipeline.assemble  videos/stories/ep1-1-shattering-vesta --check
  python3 -m pipeline.assemble  videos/stories/ep1-1-shattering-vesta
"""
from pipeline.assemble import Shot

SLUG = "ep1-1-shattering-vesta"
SCORE_PRESET = "roche_action"
SCORE_DURATION = 200.0

# Cast:
#   VELA (Albedo Lineage Red-Hair Tug Pilot — kokoro: af_sky)
#   NOVA (Immortal Female Android — kokoro: jf_alpha)
#   KIRA (Starfarer Strike Commander Rival — kokoro: bf_emma)
DIALOGUE = [
    ("vo_01_vesta_intro.mp3", [
        ("VELA", "To rebuild dead Mars into a living world, we have to hit it with forty-five-kilometer-per-second rock streams — fast enough to blast the planet apart. So over fifty years, we towed a five-hundred-twenty-five-kilometer asteroid from the Asteroid Belt: four Vesta. Today, we shatter it into a protective shield ring around Mars.", 0.0),
    ]),
    ("vo_02_roche_raid.mp3", [
        ("NOVA", "Eight thousand six hundred ten kilometers — we are inside Mars's Roche limit. Vesta's crust is shearing along the equator. Wait — alert! Three Starfarer assault cutters dropping onto thruster grid seven. They are cutting our six-exawatt fusion arrays!", 0.20),
        ("VELA", "Hold vector! Let Mars rip it open!", 0.0),
    ]),
    ("vo_03_kira_clash.mp3", [
        ("KIRA", "Stand down, Ringwright. The Assembly gave Jupiter's Star Rail priority — those fusion drives belong on the rail, not sacrificed to a dead red rock.", 0.20),
        ("VELA", "Pull those drives before eight thousand kilometers and Vesta flies past Mars intact — no Sandbag Ring, no five-hundred-year rebuild. You are not taking them!", 0.0),
    ]),
    ("vo_04_nova_12g.mp3", [
        ("NOVA", "Kira's flagship is locking weaponized grapple claws on our tail. Baseline interceptors black out above six g.", 0.20),
        ("VELA", "I am not baseline, Nova. Lock the harness — taking us down the equatorial fracture at twelve g!", 0.0),
    ]),
    ("vo_05_chasm_dogfight.mp3", [
        ("KIRA", "She is insane — that canyon wall is lifting straight off the mantle! Keep lock!", 0.20),
        ("VELA", "Now, Nova! Full retrograde burst — blow the anchor bolts on that five-hundred-meter slab!", 0.20),
        ("NOVA", "Bolts blown. Tidal shear is taking the monolith — Kira's grapple claws are severed!", 0.0),
    ]),
    ("vo_06_roche_breakup.mp3", [
        ("NOVA", "Eight thousand kilometers locked. Kira's cutters are breaking off clear of the debris cone. Two hundred twelve quintillion kilograms of dry basalt and iron are unzipping into orbit.", 0.25),
        ("VELA", "Send the green signal to Mercury's Forge. Fire the first salvo.", 0.0),
    ]),
    ("vo_07_first_salvo.mp3", [
        ("NOVA", "First forty-five-kilometer-per-second iron-rock stream grazing at ten degrees. Five hundred twelve thousand kilograms per square meter stopping column — impact energy absorbed cleanly inside the ring.", 0.0),
    ]),
    ("vo_08_ring_ignites.mp3", [
        ("NOVA", "Ring equilibrium holding at two thousand two hundred fifty-one Kelvin — radiating six point nine four zettawatts straight to deep space, safely below boiling.", 0.25),
        ("VELA", "And Jupiter still gets its Star Rail. We do not choose between worlds — we build them all.", 0.0),
    ]),
    ("vo_09_heirloom_payoff.mp3", [
        ("NOVA", "Sola cut that blue Sahara glass a century ago on Earth. She would have loved this view, Vela.", 0.25),
        ("VELA", "Mars has its shield. Five hundred years of fire — and then the oceans.", 0.0),
    ]),
    ("vo_10_end.mp3", [
        ("VELA", "Five hundred years of fire. Then we wake the red planet.", 0.0),
    ]),
]

# New action/character keyframes (generated conditioned on stories/references/{vela,nova,kira}_ref.png)
KEYFRAME_PROMPTS = {
    "sv_01": (
        1101,
        "Photorealistic 70mm IMAX live-action hard sci-fi close-up inside a cramped zero-G orbital salvage tug cockpit bathed in pulsing crimson alarm light and amber holo-telemetry: young woman Vela with unnaturally ultrawhite luminous porcelain skin, vivid unnatural bright crimson-red hair floating and whipping dynamically in zero-G, deep unnatural piercing steady bright electric-blue eyes, wearing a battered matte-charcoal and brushed-titanium EVA flight rig with glowing amber collar clips and a thumb-sized translucent blue fused-glass shard on a braided titanium cord tethered to her chest plate. Her gloved hands grip dual flight sticks; through the curved armored canopy behind her, Vesta's dark jagged basalt cliffs are cracking apart under gigantic rust-red Mars looming in starry blackness. Crisp cinema realism, 16:9 widescreen, zero text.",
    ),
    "sv_02": (
        1102,
        "Photorealistic 70mm IMAX live-action hard sci-fi medium shot inside a sleek military Starfarer orbital assault bridge bathed in cold blue-white and crimson tactical lighting: fierce commander Kira, baseline human woman in her mid-30s with weathered olive-tan skin, sharp steel-grey eyes, faint eyebrow scar, tight dark military undercut hair, wearing deep-navy and gunmetal-grey Starfarer assault EVA armor with crimson chest rank stripe, leaning forward intently over a holographic targeting console. Through the wide armored canopy behind her, angular Starfarer assault cutters clamp heavy magnetic grapple claws onto a colossal blazing blue-white 6-exawatt fusion thruster pylon bolted into Vesta's fracturing dark basalt ridge beneath huge rust-red Mars. Hard sci-fi cinema realism, 16:9 widescreen, zero text.",
    ),
    "sv_03": (
        1103,
        "Photorealistic 70mm IMAX live-action hard sci-fi medium close-up inside the tug-skiff cockpit beside the pilot seat: sleek humanoid female android NOVA with polished matte-white ceramic armor plating, exposed brushed-titanium articulated neck and shoulder mechanical joints, luminous expressive synthetic alabaster face with delicate engineering seams, sleek white-silver ceramic cranial cowling, and vivid luminous glowing electric-cyan optical irises. She braces firmly against the high-G cockpit console as glowing amber-and-cyan holographic orbital shear vectors reflect across her white ceramic cheek; red alarm strobes and huge rust-red Mars glow through the side viewport. Ultra-detailed hard sci-fi robotics realism, 16:9 widescreen, zero text.",
    ),
    "sv_04": (
        1104,
        "Kinetic photorealistic 70mm IMAX hard sci-fi action wide shot inside a colossal dark basalt canyon on protoplanet 4 Vesta literally tearing apart in real-time tidal shear: mountain-sized jagged basalt monoliths detach and float upward off the cracking equatorial chasm toward gigantic rust-red Mars filling the starry sky above. Banking sharply through the collapsing canyon at 12 g is Vela's agile battered charcoal-and-amber orbital tug-skiff leaving a blinding blue-white fusion exhaust trail, narrowly evading a sleek dark-navy Starfarer assault cutter diving in close pursuit firing glowing plasma-tipped magnetic grapple harpoons past tumbling boulders and dust plumes. Epic hard sci-fi cinematography, 16:9 widescreen, zero text.",
    ),
    "sv_05": (
        1105,
        "Emotional photorealistic 70mm IMAX live-action hard sci-fi cinematic two-shot inside the quiet panoramic cockpit of an orbital tug overlooking Mars's newly ignited blazing golden-amber Sandbag Ring through the wide glass canopy: in the foreground, Vela (unnaturally ultrawhite luminous porcelain skin, vivid unnatural bright crimson-red hair floating softly in zero-G, deep piercing steady bright electric-blue eyes reflecting golden ringlight, charcoal-titanium EVA rig) gently holds up a thumb-sized translucent blue fused-Sahara-glass shard on a braided titanium cord so the golden light catches its edges; beside her sits sleek matte-white ceramic female android NOVA (brushed-titanium neck joints, expressive alabaster face, glowing electric-cyan irises) watching with quiet reverence. Warm golden rim-light contrasting with cool cockpit cyan, 16:9 widescreen, zero text.",
    ),
}

TIMELINE = [
    Shot(
        "card", 3.2,
        lines=("SHATTERING VESTA",),
        subtitle="SEEDING THE UNIVERSE  ·  ACTION SERIES  ·  ARC 1, EPISODE 1  ·  YEAR +145",
        main_title=True,
        fade_in=0.4, fade_out=0.35,
        label="1. Opening Title Card",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_03", still_name="vr_03.png", vo_name="vo_01_vesta_intro.mp3",
        banner_title="PROTOPLANET 4 VESTA  ·  525 KM ASTEROID",
        banner_sub="TOWED 50 YEARS FROM THE BELT TO BECOME MARS'S SHIELD RING",
        hud_lines=("MASS: 2.59 x 10^20 KG DRY ROCK", "6.0 EW FUSION THRUSTERS · 0.05% FORGE"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_out",
        label="2. Intro: What 4 Vesta Is & Mission [FLOW]",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sv_01", still_name="sv_01.png", vo_name="vo_02_roche_raid.mp3",
        banner_title="4 VESTA ORBIT  ·  YEAR +145",
        banner_sub="VELA & NOVA — RINGWRIGHT TUG-SKIFF",
        hud_lines=("ALTITUDE: 8,610 KM (ROCHE: 8,637 KM)", "ALERT: STARFARER RAID ON ARRAY 07"),
        hud_color="0xFFB347",
        ken_burns="zoom_in",
        label="3. Vela Cockpit: Roche Limit & Raid Alert",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sv_02", still_name="sv_02.png", vo_name="vo_03_kira_clash.mp3",
        banner_title="STARFARER RAID  ·  COMMANDER KIRA",
        banner_sub="PRIORITY WAR: JOVIAN RAIL VS. MARS RING",
        hud_lines=("TARGET CAPTURE ORBIT: 8,000 KM", "NO THRUST = NO SANDBAG RING"),
        hud_color="0xFF5E5B",
        ken_burns="pan_right",
        label="4. Kira Confrontation Over Thruster 07",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sv_03", still_name="sv_03.png", vo_name="vo_04_nova_12g.mp3",
        banner_title="NOVA  ·  STEWARD FIELD AVATAR",
        banner_sub="ALBEDO CLADE VASCULAR OVERDRIVE",
        hud_lines=("BASELINE BLACKOUT: > 6 G", "VELA LIMIT: 12 G · NOVA FRAME: 50 G"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="5. NOVA Co-Pilot: 12-G Gambit",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sv_04", still_name="sv_04.png", vo_name="vo_05_chasm_dogfight.mp3",
        banner_title="EQUATORIAL FRACTURE CHASM  ·  12 G TURN",
        banner_sub="TIDAL SHEAR MONOLITH SEPARATION",
        hud_lines=("G-LOAD: 12.1 G (VASCULAR REINFORCED)", "500-M BASALT SLAB DETACHING"),
        hud_color="0xFFB347",
        ken_burns="pan_left",
        label="6. 12-G Chasm Dogfight & Anchor Blow",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_04", still_name="vr_04.png", vo_name="vo_06_roche_breakup.mp3",
        banner_title="8,000 KM CAPTURE  ·  ROCHE DISRUPTION",
        banner_sub="MARS'S TIDES UNZIP 4 VESTA INTO ORBIT",
        hud_lines=("RING MASS: 2.12 x 10^20 KG DRY ROCK", "SPAN: 5,000 -> 28,000 KM (24.5x MARS)"),
        hud_color="0xFFB347",
        ken_burns="zoom_in",
        label="7. Vesta Shatters Into Ring [FLOW]",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_05", still_name="vr_05.png", vo_name="vo_07_first_salvo.mp3",
        banner_title="FIRST SALVO  ·  45 KM/S GRAZING CAPTURE",
        banner_sub="MERCURY IRON-ROCK STREAM AT 10 DEG GRAZE",
        hud_lines=("COLUMN DENSITY: 512,000 KG/M2", "STOPS 57-M BOULDERS · ZERO SPLASH"),
        hud_color="0x5CE1E6",
        ken_burns="pan_left",
        label="8. First 45 km/s Salvo Caught [FLOW]",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_06", still_name="vr_06.png", vo_name="vo_08_ring_ignites.mp3",
        banner_title="THE SANDBAG RING IGNITES  ·  2,251 K",
        banner_sub="RADIATING 6.94 ZETTAWATTS DIRECTLY TO SPACE",
        hud_lines=("TEMP: 2,251 K (BELOW ROCK BOILING)", "500-YR MARS REBUILD BEGINS"),
        hud_color="0xFFB347",
        ken_burns="zoom_out",
        label="9. Blazing 2,251 K Saturn Ring [FLOW]",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sv_05", still_name="sv_05.png", vo_name="vo_09_heirloom_payoff.mp3",
        banner_title="THE ALBEDO LINEAGE  ·  YEAR +145",
        banner_sub="SOLA'S BLUE SAHARA GLASS SHARD — EARTH TO MARS",
        hud_lines=("MARS REBORN TARGET: YEAR +1,100", "NEXT: ARC 1, EP 2 — THE CHURN"),
        hud_color="0x57E389",
        ken_burns="zoom_in",
        label="10. Vela & NOVA: Sahara Glass Payoff",
    ),
    Shot(
        "card", 4.0,
        vo_name="vo_10_end.mp3",
        lines=("MARS HAS ITS SHIELD.",),
        subtitle="NEXT: ARC 1, EPISODE 2 — THE CHURN  ·  YEAR +1,010",
        main_title=True,
        fade_in=0.4, fade_out=0.6,
        label="11. End Title Card (VELA)",
    ),
    Shot(
        "card", 4.5,
        lines=("SEEDING THE UNIVERSE",),
        subtitle="ACTION SERIES  ·  ARC 1, EPISODE 1: SHATTERING VESTA  ·  CREATED WITH GEMINI NEON\n\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
        fade_in=0.5, fade_out=0.8,
        label="12. Closing Credit Card",
    ),
]
