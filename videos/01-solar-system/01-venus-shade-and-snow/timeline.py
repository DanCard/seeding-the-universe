"""Video 1: FREEZING HELL & BUILDING VENUS'S SEAS (Venus Shade & Snow).

Run from /home/dcar/projects/seeding-the-universe:
  python3 -m pipeline.keyframes videos/01-solar-system/01-venus-shade-and-snow
  python3 -m pipeline.audio     videos/01-solar-system/01-venus-shade-and-snow
  python3 -m pipeline.assemble  videos/01-solar-system/01-venus-shade-and-snow
"""
from pipeline.assemble import Shot

SLUG = "01-venus-shade-and-snow"
SCORE_PRESET = "cosmic_am"
SCORE_DURATION = 165.0

# Permanent Character Cast:
#   ARTHUR (British Orbital Physicist) · VIKTOR (Slavic Chief Industrial Engineer)
#   NOVA (Female Android) · VELA (Red-Hair Orbital Heroine) · SOLA (Yellow-Hair Biosphere Heroine)
DIALOGUE = [
    ("vo_01_problem.mp3", [
        ("ARTHUR", "Venus is Earth's twin in size and gravity — buried under a nightmare. Ninety-two bars of crushing carbon dioxide trap heat at four hundred sixty-five degrees Celsius, hot enough to melt lead on the surface.", 0.0),
    ]),
    ("vo_02_shade.mp3", [
        ("VIKTOR", "Moving Venus before cooling it wastes millennia. Instead, Mercury's Forge ships ultrathin mirror tiles to Venus's L1 Lagrange point — assembling a permanent planetary sunshade that cuts off the Sun completely for the big freeze.", 0.0),
    ]),
    ("vo_03_freeze.mp3", [
        ("NOVA", "Plunged into perpetual night, Venus's hellish sky collapses. Over two centuries, ninety-two bars of carbon dioxide freeze into falling blizzards — burying ancient lava plains under seven hundred meters of blinding dry-ice snow.", 0.0),
    ]),
    ("vo_04_split.mp3", [
        ("VELA", "Venus cannot keep all that carbon. Autonomous ice-crawlers carve colossal blocks of frozen carbon dioxide and fire half across the Solar System along The Lane — delivering the atmosphere Mars desperately needs.", 0.0),
    ]),
    ("vo_05_hydrogen.mp3", [
        ("VIKTOR", "To turn the remaining carbon dioxide into oceans, you need hydrogen. No giant fleet of tanker ships is required: fusion powered Jupiter Dippers and railguns fire unpowered solid hydrogen capsules inward, caught cleanly by Venus's orbiting skyhooks.", 0.0),
    ]),
    ("vo_06_bosch.mp3", [
        ("NOVA", "React remaining carbon dioxide with hydrogen via the Bosch process: pure carbon falls as dark graphite, while water floods the air. Reaction heat briefly flashes the seas into a thirty-seven-bar steam sky that radiates away in a century.", 0.0),
    ]),
    ("vo_07_oceans.mp3", [
        ("SOLA", "Then the steam sky breaks. With the permanent L1 shade dialed back to forty-seven percent blocking, a planetary monsoon fills four hundred nine meters of warm copper-amber seas across Venus's ancient basalt basins.", 0.0),
    ]),
    ("vo_08_moon.mp3", [
        ("ARTHUR", "And by year seven hundred, rising above those living waves is an impossible sight: Mercury itself, orbiting at three hundred thousand kilometers, spanning point eight six degrees to cast total solar eclipses across Venus. Next: how Mercury moved itself.", 0.0),
    ]),
    ("vo_09_end.mp3", [
        ("NOVA", "Ninety-two bars of hell — turned into four hundred meters of living ocean.", 0.0),
    ]),
]

KEYFRAME_PROMPTS = {
    "vs_01": (
        901,
        "Awe-inspiring photorealistic 70mm IMAX wide aerial vista plunging beneath thick choking golden-amber sulfuric acid clouds on hellish Venus. Jagged dark basalt mountain ridges glow faintly in oppressive orange atmospheric haze under crushing 92-bar air, distant volcanic vents shimmering with heat haze. Denis Villeneuve hard sci-fi documentary cinema, 16:9 widescreen, zero text.",
    ),
    "vs_02": (
        902,
        "Monumental photorealistic 70mm IMAX deep-space wide shot of a colossal glittering hexagonal metallic mirror sunshade megastructure hovering at the Sun-Venus L1 point against pitch-black starry space, reflecting blinding solar glare while casting a crisp dark eclipse shadow across golden-clouded Venus in the background. Ultra-detailed hard sci-fi VFX, 16:9 widescreen, zero text.",
    ),
    "vs_03": (
        903,
        "Surreal photorealistic 70mm IMAX wide planetary landscape on frozen night-side Venus during the Great Freeze. Endless howling blizzards of sparkling white dry-ice carbon dioxide snow bury jagged black basalt mountain ranges under hundreds of meters of pale drifts, illuminated by eerie electric-cyan atmospheric static lightning across a pitch-black starry twilight sky. Zero humans, 16:9 widescreen, zero text.",
    ),
    "vs_04": (
        904,
        "Dramatic photorealistic 70mm IMAX wide shot on Venus's frozen dry-ice snow plains under starry twilight. Massive autonomous tracked laser-harvesters carve giant gleaming white blocks of frozen CO2 while a colossal tilted electromagnetic mountain-slope mass driver fires bright cyan-lit ice payloads skyward toward Mars along The Lane. Zero humans, hard sci-fi industrial megastructure, 16:9 widescreen, zero text.",
    ),
    "vs_05": (
        905,
        "Photorealistic 70mm IMAX orbital wide shot above dark shaded Venus showing a colossal spinning titanium orbital skyhook tether catching gleaming frost-covered solid-hydrogen cargo capsules streaking in from deep space with subtle pale cyan RCS thruster puffs against pitch-black starry space. Hard sci-fi orbital mechanics VFX, 16:9 widescreen, zero text.",
    ),
    "vs_06": (
        906,
        "Epic photorealistic 70mm IMAX orbital vista of Venus during the Bosch monsoon: swirling colossal white-and-amber superheated steam cyclones wrap the darkened globe, crackling with vast webs of golden-white planetary lightning as dark graphite rain and hot water vapor radiate glowing heat into starry space beneath the distant L1 shade ring. 16:9 widescreen, zero text.",
    ),
    "vs_07": (
        907,
        "Breathtaking photorealistic 70mm IMAX wide coastal vista on newly terraformed Venus. Warm sparkling copper-amber and turquoise ocean surf breaks gently against wet black volcanic basalt cliffs and terraced dark-sand coves beneath soft silver-white clouds and warm filtered sunlight. Pristine newborn planetary ocean, zero cities, hard sci-fi nature cinema, 16:9 widescreen, zero text.",
    ),
    "vs_08": (
        908,
        "Unforgettable photorealistic 70mm IMAX twilight ocean vista on terraformed Venus: towering over the calm glassy sea hangs giant copper-tinted cratered Mercury directly eclipsing the Sun, framing a blazing white diamond-ring solar corona reflected across dark rippling ocean waves and wet basalt sea stacks. Epic hard sci-fi cinematography, 16:9 widescreen, zero text.",
    ),
}

TIMELINE = [
    Shot(
        "card", 3.5,
        lines=("FREEZING HELL &", "BUILDING VENUS'S SEAS"),
        subtitle="SEEDING THE UNIVERSE  ·  PART 1: THE VENUS SHADE  ·  YEAR +100 -> +700",
        fade_in=0.5, fade_out=0.4,
        label="1. Cold Open Title Card",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vs_01", still_name="vs_01.png", vo_name="vo_01_problem.mp3",
        banner_title="THE VENUS PROBLEM  ·  YEAR +100",
        banner_sub="EARTH'S TWIN UNDER A 92-BAR GREENHOUSE TRAP",
        hud_lines=("SURFACE TEMP: 465 C (LEAD MELTS)", "CO2 MASS: 4.8 x 10^20 KG"),
        hud_color="0xFFB347",
        ken_burns="zoom_in",
        label="2. The Venus Problem (ARTHUR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vs_02", still_name="vs_02.png", vo_name="vo_02_shade.mp3",
        banner_title="THE PERMANENT L1 SHADE  ·  YEAR +100",
        banner_sub="MERCURY-BUILT HEXAGONAL MIRROR SHIELD AT L1",
        hud_lines=("FREEZE MODE: 100% SUN BLOCK", "PERMANENT OCEAN MODE: 47% BLOCK"),
        hud_color="0x5CE1E6",
        ken_burns="pan_right",
        label="3. Permanent L1 Sunshade (VIKTOR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vs_03", still_name="vs_03.png", vo_name="vo_03_freeze.mp3",
        banner_title="THE GREAT FREEZE  ·  YEAR +100 -> +300",
        banner_sub="92 BAR CO2 COLLAPSES INTO DRY-ICE SNOW",
        hud_lines=("SNOWFALL DEPTH: ~700 METERS", "SURFACE TEMP DROPS BELOW -80 C"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_out",
        label="4. The Great Freeze (NOVA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vs_04", still_name="vs_04.png", vo_name="vo_04_split.mp3",
        banner_title="THE 50/50 SPLIT  ·  THE LANE  ·  YEAR +300",
        banner_sub="HALF OF VENUS'S FROZEN CO2 LAUNCHED TO MARS",
        hud_lines=("EXPORT TO MARS: ~2.4 x 10^20 KG", "RETAINED FOR VENUS SEAS: 50%"),
        hud_color="0x57E389",
        ken_burns="pan_left",
        label="5. 50/50 Split via The Lane (VELA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vs_05", still_name="vs_05.png", vo_name="vo_05_hydrogen.mp3",
        banner_title="THE HYDROGEN PIPELINE  ·  YEAR +300 -> +350",
        banner_sub="FUSION-POWERED JUPITER DIPPERS -> ORBITAL SKYHOOKS",
        hud_lines=("FLEET TANKER COUNT: ZERO", "FUSION DIPPERS + H2 CAPSULES"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="6. Orbital Skyhook Hydrogen Capture (VIKTOR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vs_06", still_name="vs_06.png", vo_name="vo_06_bosch.mp3",
        banner_title="THE BOSCH MONSOON  ·  YEAR +350 -> +450",
        banner_sub="CO2 + 2H2 -> SOLID GRAPHITE + STEAM SKY",
        hud_lines=("TRANSIENT STEAM SKY: ~37 BAR", "RADIATES AT 280 W/M2 (~100 YR)"),
        hud_color="0xFFB347",
        ken_burns="pan_right",
        label="7. The Bosch Steam Monsoon (NOVA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vs_07", still_name="vs_07.png", vo_name="vo_07_oceans.mp3",
        banner_title="FIRST OCEANS OF VENUS  ·  YEAR +450",
        banner_sub="WARM COPPER-AMBER SEAS UNDER 47% SHADE",
        hud_lines=("OCEAN DEPTH: 409 M GLOBAL EQUIV.", "GRAVITY: 0.90 G · AIR BREATHABLE"),
        hud_color="0x57E389",
        ken_burns="zoom_out",
        label="8. First Oceans of Venus (SOLA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="vs_08", still_name="vs_08.png", vo_name="vo_08_moon.mp3",
        banner_title="THE NEW MOON  ·  YEAR +700",
        banner_sub="MERCURY AT 300,000 KM CASTS TOTAL ECLIPSES",
        hud_lines=("MERCURY WIDTH: 0.86 DEG vs 0.74 SUN", "NEXT: MOVING MERCURY WITH ROCK"),
        hud_color="0xFFB347",
        ken_burns="zoom_in",
        label="9. Mercury Total Solar Eclipse (ARTHUR)",
    ),
    Shot(
        "card", 4.2,
        vo_name="vo_09_end.mp3",
        lines=("NINETY-TWO BARS OF HELL.", "FOUR HUNDRED METERS OF OCEAN."),
        subtitle="SEEDING THE UNIVERSE",
        main_title=True,
        fade_in=0.4, fade_out=0.6,
        label="10. End Title Card (NOVA)",
    ),
    Shot(
        "card", 4.5,
        lines=("SEEDING THE UNIVERSE",),
        subtitle="PART 1: FREEZING HELL & BUILDING VENUS'S SEAS  ·  CREATED WITH GEMINI NEON\n\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
        fade_in=0.5, fade_out=0.8,
        label="11. Closing Credit Card",
    ),
]
