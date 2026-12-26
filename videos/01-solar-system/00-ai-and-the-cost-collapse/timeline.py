"""Video 0: WHY TERRAFORMING BECOMES ALMOST FREE (AI & The Cost Collapse).

Run from /home/dcar/projects/seeding-the-universe:
  python3 -m pipeline.keyframes videos/01-solar-system/00-ai-and-the-cost-collapse
  python3 -m pipeline.audio     videos/01-solar-system/00-ai-and-the-cost-collapse
  python3 -m pipeline.assemble  videos/01-solar-system/00-ai-and-the-cost-collapse
"""
from pipeline.assemble import Shot

SLUG = "00-ai-and-the-cost-collapse"
SCORE_PRESET = "forge_cm"
SCORE_DURATION = 160.0

# Permanent Character Cast:
#   ARTHUR (British Orbital Physicist) · VIKTOR (Slavic Chief Industrial Engineer)
#   NOVA (Female Android) · SOLA (Sahara Heroine) · VELA (Mars/Venus Orbital Heroine)
DIALOGUE = [
    ("vo_01_cost.mp3", [
        ("ARTHUR", "Every time someone proposes terraforming Mars or Venus, the first objection is money. Moving planets sounds like quadrillions of dollars no nation could ever afford.", 0.0),
    ]),
    ("vo_02_ai.mp3", [
        ("VIKTOR", "That objection assumes human labor and Earth built hardware. What changes everything is super capable AI on Earth — running dark, fully automated factories that never sleep, never strike, and never charge wages.", 0.0),
    ]),
    ("vo_03_replicate.mp3", [
        ("NOVA", "Once autonomous robots can mine raw ore, refine steel, and assemble exact copies of themselves, the cost of megastructures collapses toward zero. Energy and raw rock are free in space.", 0.0),
    ]),
    ("vo_04_sahara.mp3", [
        ("SOLA", "Humanity doesn't start in deep space. Robotic swarms prove the economics right here on Earth — carving canals into barren Saharan basins and sintering desert sand into gleaming ocean seawalls.", 0.0),
    ]),
    ("vo_05_seed.mp3", [
        ("VIKTOR", "And that unlocks the single rule of cheap space engineering: never ship a megastructure from Earth. Ship a single five hundred tonne robotic seed factory — and let it eat the destination world.", 0.0),
    ]),
    ("vo_06_mercury.mp3", [
        ("NOVA", "Land one five-hundred-tonne smelter on iron-rich Mercury, where sunlight is ten times brighter than on Earth. Within decades, self-replicating robots coat the horizon in mirrors — unlocking eleven point three zettawatts of free solar power.", 0.0),
    ]),
    ("vo_07_forge.mp3", [
        ("VELA", "From that moment on, Earth pays nothing. Mercury's solar swarm refines its own metal into Venus's permanent sunshade, powers hundred-kilometer mass drivers, and funds the entire reconstruction of the Solar System.", 0.0),
    ]),
    ("vo_08_next.mp3", [
        ("ARTHUR", "With AI labor free, compact fusion unlocked for the outer system, and solar energy limitless, terraforming stops being a budget fantasy — and becomes pure orbital mechanics. Next: freezing Venus's ninety-two-bar sky into snow.", 0.0),
    ]),
    ("vo_09_end.mp3", [
        ("NOVA", "The labor is free. Now let's do the physics.", 0.0),
    ]),
]

KEYFRAME_PROMPTS = {
    "ai_01": (
        801,
        "Awe-inspiring photorealistic 70mm IMAX deep-space wide shot showing golden-clouded Venus on the left, sunlit blue-and-white Earth in the center, and dusty rust-red Mars on the right aligned in crisp sunlight against pitch-black starry space. Monumental planetary scale, ultra-sharp hard sci-fi documentary cinema, 16:9 widescreen, zero text.",
    ),
    "ai_02": (
        802,
        "Photorealistic 70mm IMAX wide interior vista of a colossal dark-floor fully automated lights-out aerospace gigafactory on Earth. Hundreds of sleek multi-jointed industrial robotic arms and overhead gantry drones assemble giant titanium spacecraft hulls and gleaming hexagonal solar mirror panels in dim shadow lit only by vivid electric-cyan laser welders and golden spark showers. Zero humans anywhere, Denis Villeneuve industrial sci-fi cinematography, 16:9 widescreen, zero text.",
    ),
    "ai_03": (
        803,
        "Sweeping photorealistic 70mm IMAX aerial vista of an exponential self-replicating autonomous robotic industrial complex spreading across sunlit rocky desert plains. Geometrically repeating rows of gleaming metallic arc-furnace smelters, automated assembly domes, heavy robotic ore crawlers, and vast silver solar-mirror fields stretch all the way to the distant horizon under crisp sunlight. Zero humans, hard sci-fi megastructure realism, 16:9 widescreen, zero text.",
    ),
    "ai_04": (
        804,
        "Dramatic photorealistic 70mm IMAX wide aerial shot of a massive swarm of autonomous heavy tracked excavators and glowing orange-white plasma silica-sintering crawlers carving a colossal wide ocean canal through golden Sahara desert dunes toward sparkling turquoise Atlantic ocean water in the distance, fusing the canal walls into dark glossy glass-basalt armor seawalls. Zero humans, crisp sunlight, hard sci-fi civil engineering cinema, 16:9 widescreen, zero text.",
    ),
    "ai_05": (
        805,
        "Dramatic photorealistic 70mm IMAX low-angle shot of a sleek, strictly finless dark-titanium heavy-lift rocket erupting out of a massive superconducting electromagnetic launch shaft carved into a steep coastal mountain peak at twilight. A sharp white Mach shockwave ring and crisp cyan electromagnetic plasma glow surround the launch portal as the smooth cylindrical dart rockets into the starry sky. Hard sci-fi aerospace cinema, 16:9 widescreen, zero text.",
    ),
    "ai_06": (
        806,
        "Photorealistic 70mm IMAX wide shot on iron-dark cratered Mercury under blinding razor-sharp sunlight and pitch-black starry sky. A heavy dark-steel autonomous cargo lander settles on pale blue retro-thrusters near a crater rim while six-legged robotic crawlers fan outward deploying vast fields of gleaming silver mirror-foil solar collectors across the dark basalt plain. Zero humans, crisp hard sci-fi cinema, 16:9 widescreen, zero text.",
    ),
    "ai_07": (
        807,
        "Awe-inspiring photorealistic 70mm IMAX orbital wide shot of scorched copper-grey Mercury encircled by a vast shimmering golden Dyson swarm of millions of orbital solar-collector rings glinting fiercely in intense sunlight. Across Mercury's dark shadowed hemisphere, glowing twin hundred-kilometer mass-driver canyons pulse with electric-cyan light against pitch-black starry space. Ultra-detailed hard sci-fi VFX, 16:9 widescreen, zero text.",
    ),
    "ai_08": (
        808,
        "Sweeping photorealistic 70mm IMAX deep-space panoramic vista: on the left looms golden-clouded Venus veiled by a colossal shimmering hexagonal L1 mirror sunshade catching crisp starlight; on the right looms rust-red Mars framed by a faint glittering dust halo of its future orbital ring against pitch-black starry space. Epic hard sci-fi VFX, 16:9 widescreen, zero text.",
    ),
}

TIMELINE = [
    Shot(
        "card", 3.5,
        lines=("WHY TERRAFORMING BECOMES", "ALMOST FREE"),
        subtitle="SEEDING THE UNIVERSE  ·  PART 0: THE AI INFLECTION  ·  YEAR +0",
        fade_in=0.5, fade_out=0.4,
        label="1. Cold Open Title Card",
    ),
    Shot(
        "visual", 8.0,
        clip_name="ai_01", still_name="ai_01.png", vo_name="vo_01_cost.mp3",
        banner_title="THE COST OBJECTION  ·  YEAR +0",
        banner_sub="WHY PLANETARY ENGINEERING SOUNDED IMPOSSIBLE",
        hud_lines=("OLD ASSUMPTION: HUMAN LABOR", "SHIPPING HARDWARE FROM EARTH"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="2. The Cost Objection (ARTHUR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="ai_02", still_name="ai_02.png", vo_name="vo_02_ai.mp3",
        banner_title="THE AI INFLECTION  ·  YEAR +5",
        banner_sub="LIGHTS-OUT AUTONOMOUS FACTORIES ON EARTH",
        hud_lines=("24/7 DARK ROBOTIC FACTORIES", "MARGINAL LABOR COST -> ZERO"),
        hud_color="0xFFB347",
        ken_burns="pan_right",
        label="3. Dark Automated Gigafactories (VIKTOR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="ai_03", still_name="ai_03.png", vo_name="vo_03_replicate.mp3",
        banner_title="EXPONENTIAL REPLICATION  ·  YEAR +10",
        banner_sub="SELF-REPLICATING SMELTERS & SOLAR SWARMS",
        hud_lines=("1 FACTORY -> 2 -> 4 -> 10,000", "SUNLIGHT & ORE ARE FREE"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_out",
        label="4. Exponential Replication (NOVA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="ai_04", still_name="ai_04.png", vo_name="vo_04_sahara.mp3",
        banner_title="PROOF ON EARTH  ·  YEAR +18",
        banner_sub="SAHARA PILOT: EXCAVATION & FUSED-SAND SEAWALLS",
        hud_lines=("AUTONOMOUS SWARMS ON EARTH", "TESTING BEFORE DEEP SPACE"),
        hud_color="0x57E389",
        ken_burns="pan_left",
        label="5. Proof on Earth's Sahara (SOLA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="ai_05", still_name="ai_05.png", vo_name="vo_05_seed.mp3",
        banner_title="SHIP ONLY THE SEED  ·  YEAR +22",
        banner_sub="ELECTROMAGNETIC LAUNCH OF A 500-TONNE FACTORY",
        hud_lines=("PAYLOAD: 500 TONNES OF ROBOTS", "BUILD MEGASTRUCTURES ON SITE"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="6. Ship Only the Seed Factory (VIKTOR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="ai_06", still_name="ai_06.png", vo_name="vo_06_mercury.mp3",
        banner_title="MERCURY SEEDING  ·  YEAR +25",
        banner_sub="10.6x EARTH SUNLIGHT  ·  IRON-RICH CRUST",
        hud_lines=("500 t SEED -> 11.3 ZW FORGE", "SELF-REPLICATING MIRROR SWARM"),
        hud_color="0xFFB347",
        ken_burns="pan_right",
        label="7. Seeding Mercury (NOVA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="ai_07", still_name="ai_07.png", vo_name="vo_07_forge.mp3",
        banner_title="THE SOLAR FORGE  ·  YEAR +80",
        banner_sub="OFF-WORLD COMPOUNDING  ·  ZERO EARTH BUDGET",
        hud_lines=("POWER: 1.13 x 10^22 WATTS", "FUSION + SOLAR REBUILD SOL"),
        hud_color="0xFFB347",
        ken_burns="zoom_out",
        label="8. Mercury's Solar Forge (VELA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="ai_08", still_name="ai_08.png", vo_name="vo_08_next.mp3",
        banner_title="NEXT: VENUS & MARS  ·  YEAR +100 -> +1,100",
        banner_sub="PURE ORBITAL MECHANICS AT PLANETARY SCALE",
        hud_lines=("VENUS: 409 M SEAS (YEAR +450)", "MARS: 0.42 G @ 1.20 AU (+1,100)"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="9. Next: Venus & Mars (ARTHUR)",
    ),
    Shot(
        "card", 4.2,
        vo_name="vo_09_end.mp3",
        lines=("THE LABOR IS FREE.", "NOW LET'S DO THE PHYSICS."),
        subtitle="SEEDING THE UNIVERSE",
        main_title=True,
        fade_in=0.4, fade_out=0.6,
        label="10. End Title Card (NOVA)",
    ),
    Shot(
        "card", 4.5,
        lines=("SEEDING THE UNIVERSE",),
        subtitle="PART 0: WHY TERRAFORMING BECOMES ALMOST FREE  ·  CREATED WITH GEMINI NEON\n\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
        fade_in=0.5, fade_out=0.8,
        label="11. Closing Credit Card",
    ),
]
