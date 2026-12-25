"""Video 2: MOVING MERCURY WITH ITS OWN ROCK (The Double Engine).

Run from /home/dcar/projects/seeding-the-universe:
  python3 -m pipeline.keyframes videos/01-solar-system/02-mercury-the-double-engine
  python3 -m pipeline.audio     videos/01-solar-system/02-mercury-the-double-engine
  python3 -m pipeline.assemble  videos/01-solar-system/02-mercury-the-double-engine
"""
from pipeline.assemble import Shot

SLUG = "02-mercury-the-double-engine"
SCORE_PRESET = "forge_cm"
SCORE_DURATION = 165.0

# Permanent Character Cast:
#   ARTHUR (British Orbital Physicist) · NOVA (Female Android)
#   VIKTOR (Slavic Chief Industrial Engineer) · VELA (Red-Hair Orbital Heroine) · RYAN (Modern British Flight Director)
DIALOGUE = [
    ("vo_01_puzzle.mp3", [
        ("ARTHUR", "The Solar System hands us two giant orbital problems at once: Mars is too small and too cold at one point five two AU, while scorched iron-rich Mercury sits wasted next to the Sun. One single engine solves both.", 0.0),
    ]),
    ("vo_02_forge.mp3", [
        ("NOVA", "Mercury's solar swarm harvests five point five four zettawatts — one point four five hundred-thousandths of the Sun's total light — feeding twin hundred-kilometer superconducting mass drivers carved straight into Mercury's crust.", 0.0),
    ]),
    ("vo_03_rock.mp3", [
        ("VIKTOR", "Why burn precious Jovian ice as rocket fuel? Instead, Mercury mines twelve point seven percent of its own crust — forty two sextillion kilograms of dense iron rock — and fires it backward at up to one hundred eight kilometers per second.", 0.0),
    ]),
    ("vo_04_spiral.mp3", [
        ("VELA", "Every shot kicks Mercury forward into a higher solar orbit. Over one thousand years, pure Newtonian recoil spirals Mercury outward from point three eight seven to point seven two three AU — conserving one hundred percent of Jupiter's ice for living oceans.", 0.0),
    ]),
    ("vo_05_stream.mp3", [
        ("RYAN", "Now follow the exhaust. Those iron-rich rock packets climb across the inner Solar System — tilted cleanly out of Earth's orbital plane for safety — and arrive head-on at Mars's orbit traveling forty-five kilometers per second.", 0.0),
    ]),
    ("vo_06_braking.mp3", [
        ("ARTHUR", "Because Mercury's rock hits Mars head-on against its orbit, it delivers sixty-four to seventy-seven percent of the braking needed to drop Mars inward to one point two zero AU — relaxing Jupiter's moon-rock stream and warming Mars permanently.", 0.0),
    ]),
    ("vo_07_wedding.mp3", [
        ("NOVA", "After a millennium of thrust, Mercury arrives at Venus — twelve point seven percent lighter, glowing faintly copper-grey — and slips smoothly into a three-hundred-thousand-kilometer orbit as Venus's permanent tide-raising moon.", 0.0),
    ]),
    ("vo_08_catch.mp3", [
        ("VELA", "Mercury now gives Venus real tides and total solar eclipses. Yet one terrifying problem remains at Mars: forty-five-kilometer-per-second rock carries sixty-two times Mars's escape energy. Next: how shattering Vesta catches it without blowing Mars apart.", 0.0),
    ]),
    ("vo_09_end.mp3", [
        ("VIKTOR", "Mercury fired its own rock — and rebuilt two planets at once.", 0.0),
    ]),
]

KEYFRAME_PROMPTS = {
    "me_01": (
        911,
        "Awe-inspiring photorealistic 70mm IMAX deep-space wide shot of the inner Solar System: the blinding white-gold Sun on the far left with scorched tiny Mercury hugging close, golden-clouded Venus in the center-left, pale blue Earth in the middle, and cold dusty rust-red Mars far out on the right against crisp pitch-black starry space. Hard sci-fi documentary VFX, 16:9 widescreen, zero text.",
    ),
    "me_02": (
        912,
        "Monumental photorealistic 70mm IMAX wide perspective looking straight down a colossal hundred-kilometer superconducting electromagnetic mass-driver canyon carved across iron-dark cratered Mercury. Twin glowing electric-cyan magnetic accelerator rails recede to the horizon beneath a blazing golden orbital Dyson mirror swarm glinting against pitch-black starry space. Zero humans, 16:9 widescreen, zero text.",
    ),
    "me_03": (
        913,
        "Dramatic photorealistic 70mm IMAX low-angle shot at the cliff-edge muzzle of Mercury's gigantic mass driver firing a dense hypervelocity iron-silicate rock slug into vacuum. Blinding electric-cyan electromagnetic plasma coils flare intensely along the dark titanium barrel as glowing white-hot rock dust streaks into the pitch-black starry sky. Hard sci-fi megastructure cinema, 16:9 widescreen, zero text.",
    ),
    "me_04": (
        914,
        "Epic photorealistic 70mm IMAX orbital wide shot of copper-grey Mercury blazing away from the huge glowing Sun in the background, trailing a breathtaking luminous golden-cyan exhaust stream of hypervelocity rock packets curving smoothly outward across pitch-black starry space. Monumental planetary propulsion VFX, 16:9 widescreen, zero text.",
    ),
    "me_05": (
        915,
        "Dramatic photorealistic 70mm IMAX deep-space telephoto vista showing a razor-thin shimmering golden-white stream of hypervelocity iron-rock pellets arcing gracefully high above the sunlit blue marble of Earth far below, heading steadily across pitch-black starry space toward distant rust-red Mars. Crisp hard sci-fi orbital mechanics VFX, 16:9 widescreen, zero text.",
    ),
    "me_06": (
        916,
        "Sweeping photorealistic 70mm IMAX deep-space orbital vista of rust-red Mars silhouetted against crisp stars as two luminous incoming streams converge on its orbital path: a blazing golden-amber hypervelocity iron-rock stream from Mercury on the left and a pale silvery-grey Jovian moon-rock stream from the right. Epic hard sci-fi VFX, 16:9 widescreen, zero text.",
    ),
    "me_07": (
        919,
        "Majestic photorealistic 70mm IMAX deep-space wide vista showing two completely separate spherical worlds across generous pitch-black starry space: on the right fills a large perfectly round ocean-blue and golden-amber terraformed Venus swirled with delicate white clouds, while far to the left floats a smaller perfectly spherical dark copper-grey cratered moon Mercury in crisp sunlight with wide empty starry space between them. Hard sci-fi planetary cinema, 16:9 widescreen, zero text.",
    ),
    "me_08": (
        918,
        "Tense photorealistic 70mm IMAX orbital wide shot of rust-red Mars on the left as a searing incandescent streak of 45 km/s incoming iron rock slashes past its dark limb, while on the right looms battered rocky iron-cored protoplanet 4 Vesta bathed in harsh sunlight against pitch-black starry space. High-stakes hard sci-fi VFX, 16:9 widescreen, zero text.",
    ),
}

TIMELINE = [
    Shot(
        "card", 3.5,
        lines=("MOVING MERCURY", "WITH ITS OWN ROCK"),
        subtitle="SEEDING THE UNIVERSE  ·  PART 2: THE DOUBLE ENGINE  ·  YEAR +400 -> +1,500",
        fade_in=0.5, fade_out=0.4,
        label="1. Cold Open Title Card",
    ),
    Shot(
        "visual", 8.0,
        clip_name="me_01", still_name="me_01.png", vo_name="vo_01_puzzle.mp3",
        banner_title="THE COUPLED PUZZLE  ·  YEAR +400",
        banner_sub="TWO PLANETS OUT OF PLACE · ONE SINGLE ENGINE",
        hud_lines=("MERCURY: 0.387 AU -> 0.723 AU", "MARS: 1.524 AU -> 1.200 AU"),
        hud_color="0xFFB347",
        ken_burns="zoom_in",
        label="2. The Coupled Puzzle (ARTHUR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="me_02", still_name="me_02.png", vo_name="vo_02_forge.mp3",
        banner_title="THE SOLAR FORGE  ·  5.54 ZETTAWATTS",
        banner_sub="TWIN 100-KM SUPERCONDUCTING MASS DRIVERS",
        hud_lines=("SOLAR HARVEST: 1.45 x 10^-5 L_SUN", "1,000-YEAR CONTINUOUS THRUST"),
        hud_color="0x5CE1E6",
        ken_burns="pan_right",
        label="3. Mercury's Solar Forge (NOVA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="me_03", still_name="me_03.png", vo_name="vo_03_rock.mp3",
        banner_title="FIRE THE ROCK, SAVE THE ICE",
        banner_sub="12.7% OF MERCURY LAUNCHED RETROGRADE",
        hud_lines=("ROCK MASS: 4.20 x 10^22 KG", "MUZZLE SPEED: 108.4 -> 74.3 KM/S"),
        hud_color="0xFFB347",
        ken_burns="zoom_out",
        label="4. Firing Iron-Rich Rock (VIKTOR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="me_04", still_name="me_04.png", vo_name="vo_04_spiral.mp3",
        banner_title="NEWTONIAN RECOIL  ·  YEAR +400 -> +1,400",
        banner_sub="MERCURY SPIRALS OUTWARD TO VENUS'S ORBIT",
        hud_lines=("ORBIT: 0.387 AU -> 0.723 AU", "JOVIAN ICE CONSERVED: 100%"),
        hud_color="0x57E389",
        ken_burns="pan_left",
        label="5. Recoil Spiral Outward (VELA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="me_05", still_name="me_05.png", vo_name="vo_05_stream.mp3",
        banner_title="THE RETROGRADE STREAM  ·  45 KM/S",
        banner_sub="INCLINED OUT OF EARTH'S PLANE TO MARS'S NODE",
        hud_lines=("EARTH CLEARANCE: INCLINED ARC", "ARRIVAL AT MARS: 45 KM/S HEAD-ON"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="6. The Retrograde Stream (RYAN)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="me_06", still_name="me_06.png", vo_name="vo_06_braking.mp3",
        banner_title="BRAKING MARS TO 1.20 AU",
        banner_sub="MERCURY ROCK SUPPLIES 64-77% OF MARS BRAKING",
        hud_lines=("JOVIAN PERIHELION: 0.25 -> 0.64 AU", "MARS SUNLIGHT INCREASED +61%"),
        hud_color="0xFFB347",
        ken_burns="pan_right",
        label="7. Braking Mars to 1.20 AU (ARTHUR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="me_07", still_name="me_07.png", vo_name="vo_07_wedding.mp3",
        banner_title="THE WEDDING  ·  YEAR +1,500",
        banner_sub="MERCURY CAPTURED INTO VENUS ORBIT",
        hud_lines=("FINAL MERCURY: 87.3% MASS · 2,268 KM", "ORBIT: 300,000 KM · TOTAL ECLIPSES"),
        hud_color="0x57E389",
        ken_burns="zoom_out",
        label="8. The Wedding at Venus (NOVA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="me_08", still_name="me_08.png", vo_name="vo_08_catch.mp3",
        banner_title="THE 45 KM/S CATCH PROBLEM",
        banner_sub="62x MARS ESCAPE ENERGY · DIRECT HIT = EROSION",
        hud_lines=("RAM PRESSURE: 3,038 GPA (30M ATM)", "NEXT: SHATTERING 4 VESTA"),
        hud_color="0xFFB347",
        ken_burns="zoom_in",
        label="9. Next: Shattering Vesta (VELA)",
    ),
    Shot(
        "card", 4.2,
        vo_name="vo_09_end.mp3",
        lines=("ONE ENGINE.", "TWO REBUILT WORLDS."),
        subtitle="SEEDING THE UNIVERSE",
        main_title=True,
        fade_in=0.4, fade_out=0.6,
        label="10. End Title Card (VIKTOR)",
    ),
    Shot(
        "card", 4.5,
        lines=("SEEDING THE UNIVERSE",),
        subtitle="PART 2: MOVING MERCURY WITH ITS OWN ROCK  ·  CREATED WITH GEMINI NEON\n\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
        fade_in=0.5, fade_out=0.8,
        label="11. Closing Credit Card",
    ),
]
