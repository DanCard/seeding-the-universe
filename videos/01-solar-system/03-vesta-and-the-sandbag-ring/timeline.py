"""Video 3: SHATTERING VESTA TO CATCH 45 KM/S ROCKS (The Orbital Sandbag Ring).

Run from /home/dcar/projects/seeding-the-universe:
  python3 -m pipeline.keyframes videos/01-solar-system/03-vesta-and-the-sandbag-ring
  python3 -m pipeline.audio     videos/01-solar-system/03-vesta-and-the-sandbag-ring
  python3 -m pipeline.assemble  videos/01-solar-system/03-vesta-and-the-sandbag-ring
"""
from pipeline.assemble import Shot

SLUG = "03-vesta-and-the-sandbag-ring"
SCORE_PRESET = "jovian_dm"
SCORE_DURATION = 175.0

# Permanent Character Cast:
#   ARTHUR (British Orbital Physicist) · VIKTOR (Slavic Chief Industrial Engineer)
#   VELA (Red-Hair Ringwright Heroine) · NOVA (Female Android) · RYAN (Modern British Flight Director)
DIALOGUE = [
    ("vo_01_splash.mp3", [
        ("ARTHUR", "You cannot crash forty-five-kilometer-per-second rocks straight onto bare Mars. Each impact carries sixty-two times Mars's escape energy and thirty million atmospheres of shock pressure — eroding the planet away instead of growing it.", 0.0),
    ]),
    ("vo_02_fragile.mp3", [
        ("VIKTOR", "Can you catch rocks in soft gel, deep holes, or orbital coilguns? At forty five kilometers per second, water, goo, and solid basalt all behave as plasma. And catching twenty billion tonnes per second in millimeter aligned magnetic rings is insanely fragile.", 0.0),
    ]),
    ("vo_03_vesta.mp3", [
        ("VELA", "The real answer has zero moving parts: build a passive armor shield out of an entire asteroid. Over fifty years — using just zero point zero five percent of Mercury's Forge — we steer bone-dry basalt protoplanet four Vesta into an eight-thousand-kilometer orbit around Mars.", 0.0),
    ]),
    ("vo_04_roche.mp3", [
        ("NOVA", "Eight thousand kilometers sits inside Mars's eight-thousand-six-hundred-thirty-seven-kilometer Roche limit. Mars's tidal gravity rips Vesta cleanly apart — stretching two hundred twelve quintillion kilograms of dry basalt and iron into a colossal equatorial Sandbag Ring.", 0.0),
    ]),
    ("vo_05_column.mp3", [
        ("RYAN", "Stretched from five thousand to twenty-eight thousand kilometers across, Vesta's ring spans twenty-four times Mars's surface area. At a shallow ten-degree grazing angle, incoming streams hit over five hundred thousand kilograms of rock per square meter — stopping even fifty-seven-meter boulders dead in their tracks.", 0.0),
    ]),
    ("vo_06_radiator.mp3", [
        ("NOVA", "Instead of vaporizing Mars, Vesta's wide ring acts as a gigantic planetary radiator — dumping six point nine four zettawatts of impact heat straight into space at two thousand two hundred fifty-one Kelvin: white-hot molten droplets, yet safely below rock's boiling point.", 0.0),
    ]),
    ("vo_07_brake.mp3", [
        ("VIKTOR", "Mars's gravity binds Vesta's ring one hundred times tighter than the braking force. By aiming roughly sixty four percent of incoming rock at the trailing side and thirty six percent at the leading side, we balance spin while pulling Mars steadily inward to one point two zero AU in just five hundred years.", 0.0),
    ]),
    ("vo_08_rain.mp3", [
        ("VELA", "Rock slows from the ring's inner edge and rains onto Mars below three point five kilometers per second — zero splash erosion, though orbital settling and ring glow still leave Mars a glowing magma ocean. Next: how we beat the six-thousand-year cooling trap.", 0.0),
    ]),
    ("vo_09_end.mp3", [
        ("ARTHUR", "Shatter one asteroid — and catch two worlds of rock without a single splash.", 0.0),
    ]),
]

KEYFRAME_PROMPTS = {
    "vr_01": (
        921,
        "Terrifying photorealistic 70mm IMAX orbital wide shot of bare rust-red Mars suffering a catastrophic hypervelocity 45 km/s rock impact: a blinding white-gold shock flash erupts from the planet's limb, blasting an immense expanding plume of incandescent vaporized rock straight out into pitch-black starry space. Hard sci-fi planetary physics VFX, 16:9 widescreen, zero text.",
    ),
    "vr_02": (
        922,
        "Dramatic photorealistic 70mm IMAX orbital close-up of a colossal delicate superconducting electromagnetic catcher ring orbiting Mars fracturing catastrophically under blinding electric-cyan plasma arcs and white-hot hypervelocity debris shrapnel tearing through shattered titanium coils against starry blackness. Hard sci-fi engineering failure VFX, 16:9 widescreen, zero text.",
    ),
    "vr_03": (
        923,
        "Sweeping photorealistic 70mm IMAX deep-space wide shot of colossal battered dark-basalt protoplanet 4 Vesta approaching rust-red Mars in the background. Dozens of tiny glowing blue-white fusion tug thruster plumes flare cleanly along Vesta's cratered flanks, steering the giant asteroid smoothly toward Mars's equatorial plane against crisp starry space. 16:9 widescreen, zero text.",
    ),
    "vr_04": (
        929,
        "Iconic awe-inspiring photorealistic 70mm IMAX deep-space spectacle: in the foreground, a smaller dark-grey irregular rocky asteroid 4 Vesta is tearing apart along jagged fissures into long sweeping streams of tumbling boulders and rock dust; far behind it in the right background glows a large intact, completely undamaged smooth rust-red sphere of planet Mars against pitch-black starry space. Hard sci-fi tidal Roche disruption VFX, 16:9 widescreen, zero text.",
    ),
    "vr_05": (
        925,
        "Jaw-dropping photorealistic 70mm IMAX camera positioned just above Mars's dense swirling rocky Sandbag Ring: millions of tumbling basalt boulders and gravel stretch to the horizon while an incoming hypervelocity rock stream grazes into the ring plane at a shallow angle, bursting into vivid streaks of molten orange-gold fire and glowing slag droplets against dark Mars below. 16:9 widescreen, zero text.",
    ),
    "vr_06": (
        926,
        "Unforgettable photorealistic 70mm IMAX Saturn-like orbital panorama: darkened crimson-glowing Mars surrounded by a colossal flat equatorial Sandbag Ring glowing brilliantly at 2,258 Kelvin in radiant molten gold, deep amber, and pale white-orange light against pitch-black starry space, casting fierce warm light across Mars's curved hemisphere. Ultra-detailed hard sci-fi VFX, 16:9 widescreen, zero text.",
    ),
    "vr_07": (
        927,
        "Majestic photorealistic 70mm IMAX high polar-angle orbital vista looking down on glowing Mars centered inside its vast luminous golden-amber Sandbag Ring. Two razor-sharp glowing white-gold incoming rock streams graze opposite trailing and leading edges of the bright ring asymmetrically, visualizing balanced planetary braking against pitch-black starry space. 16:9 widescreen, zero text.",
    ),
    "vr_08": (
        928,
        "Dramatic photorealistic 70mm IMAX low-orbit horizon vista above Mars's glowing cracked magma hemisphere: towering overhead spans the vast incandescent golden arch of Vesta's Sandbag Ring while soft graceful curtains of glowing amber meteor gravel spiral gently downward into Mars's tenuous glow. Epic hard sci-fi cinematography, 16:9 widescreen, zero text.",
    ),
}

TIMELINE = [
    Shot(
        "card", 3.5,
        lines=("SHATTERING VESTA TO CATCH", "45 KM/S ROCKS"),
        subtitle="SEEDING THE UNIVERSE  ·  PART 3: THE SANDBAG RING  ·  YEAR +100 -> +650",
        fade_in=0.5, fade_out=0.4,
        label="1. Cold Open Title Card",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_01", still_name="vr_01.png", vo_name="vo_01_splash.mp3",
        banner_title="THE SPLASH PROBLEM  ·  45 KM/S",
        banner_sub="DIRECT IMPACTS ERODE MARS INSTEAD OF GROWING IT",
        hud_lines=("IMPACT ENERGY: 62x MARS ESCAPE", "SHOCK PRESSURE: 3,038 GPA (30M ATM)"),
        hud_color="0xFFB347",
        ken_burns="zoom_in",
        label="2. The 45 km/s Splash Problem (ARTHUR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_02", still_name="vr_02.png", vo_name="vo_02_fragile.mp3",
        banner_title="WHY GOO, HOLES & COILGUNS FAIL",
        banner_sub="HYPERVELOCITY ROCK TURNS EVERYTHING TO PLASMA",
        hud_lines=("MASS FLUX: ~20 BILLION TONNES/SEC", "PRECISION MAGNETS = TOO FRAGILE"),
        hud_color="0xFFB347",
        ken_burns="pan_right",
        label="3. Why Coilguns Fail (VIKTOR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_03", still_name="vr_03.png", vo_name="vo_03_vesta.mp3",
        banner_title="PHASE 0: MOVE 4 VESTA  ·  YEAR +100 -> +150",
        banner_sub="DRY BASALT-AND-IRON PROTOPLANET FROM 2.36 AU",
        hud_lines=("VESTA MASS: 2.59 x 10^20 KG", "ENERGY: 0.05% OF MERCURY'S FORGE"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_out",
        label="4. Moving 4 Vesta to Mars (VELA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_04", still_name="vr_04.png", vo_name="vo_04_roche.mp3",
        banner_title="CROSSING THE ROCHE LIMIT  ·  8,637 KM",
        banner_sub="MARS'S TIDES SHATTER VESTA INTO A SANDBAG RING",
        hud_lines=("CAPTURE ORBIT: 8,000 KM", "RING MASS: 2.12 x 10^20 KG DRY ROCK"),
        hud_color="0xFFB347",
        ken_burns="zoom_in",
        label="5. Vesta Roche Shatter (NOVA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_05", still_name="vr_05.png", vo_name="vo_05_column.mp3",
        banner_title="BALLISTIC CAPTURE  ·  10 DEG GRAZE",
        banner_sub="RING SPAN: 5,000 -> 28,000 KM (24.5x MARS AREA)",
        hud_lines=("COLUMN DENSITY: 512,000 KG/M2", "STOPS 57-M ROCK BOULDERS COLD"),
        hud_color="0x5CE1E6",
        ken_burns="pan_left",
        label="6. Grazing Ballistic Capture (RYAN)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_06", still_name="vr_06.png", vo_name="vo_06_radiator.mp3",
        banner_title="THE 2,251 K RADIATOR RING",
        banner_sub="DUMPS 6.94 ZETTAWATTS DIRECTLY TO DEEP SPACE",
        hud_lines=("RING TEMP: 2,251 K (BELOW BOILING)", "500-YR COMPRESSED DELIVERY"),
        hud_color="0xFFB347",
        ken_burns="zoom_out",
        label="7. The 2,258 K Radiator Ring (NOVA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_07", still_name="vr_07.png", vo_name="vo_07_brake.mp3",
        banner_title="SELF-REGULATING ORBITAL BRAKE",
        banner_sub="GRAVITY HOLDS RING 100x TIGHTER THAN THRUST",
        hud_lines=("AIM SPLIT: ~64% TRAILING / ~36% LEADING", "BRAKING FORCE: 1.55 x 10^17 N -> 1.20 AU"),
        hud_color="0x57E389",
        ken_burns="pan_right",
        label="8. Self-Regulating Orbital Brake (VIKTOR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vr_08", still_name="vr_08.png", vo_name="vo_08_rain.mp3",
        banner_title="GENTLE GRAVEL RAIN  ·  <= 3.5 KM/S",
        banner_sub="BELOW ESCAPE SPEED · ZERO SPLASH EROSION",
        hud_lines=("MARS GROWS: 3,940 KM · 0.420 G", "NEXT: BEATING THE 6,000-YR COOLING TRAP"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="9. Gentle Gravel Rain onto Mars (VELA)",
    ),
    Shot(
        "card", 4.2,
        vo_name="vo_09_end.mp3",
        lines=("SHATTER ONE ASTEROID.", "CATCH TWO WORLDS OF ROCK."),
        subtitle="SEEDING THE UNIVERSE",
        main_title=True,
        fade_in=0.4, fade_out=0.6,
        label="10. End Title Card (ARTHUR)",
    ),
    Shot(
        "card", 4.5,
        lines=("SEEDING THE UNIVERSE",),
        subtitle="PART 3: SHATTERING VESTA TO CATCH 45 KM/S ROCKS  ·  CREATED WITH GEMINI NEON\n\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
        fade_in=0.5, fade_out=0.8,
        label="11. Closing Credit Card",
    ),
]
