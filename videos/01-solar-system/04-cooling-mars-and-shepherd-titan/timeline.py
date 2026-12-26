"""Video 4: BEATING THE 6,000-YEAR COOL-DOWN & TITAN'S TIDES (Cooling Mars & Shepherd Titan).

Run from /home/dcar/projects/seeding-the-universe:
  python3 -m pipeline.keyframes videos/01-solar-system/04-cooling-mars-and-shepherd-titan
  python3 -m pipeline.audio     videos/01-solar-system/04-cooling-mars-and-shepherd-titan
  python3 -m pipeline.assemble  videos/01-solar-system/04-cooling-mars-and-shepherd-titan
"""
from pipeline.assemble import Shot

SLUG = "04-cooling-mars-and-shepherd-titan"
SCORE_PRESET = "cosmic_am"
SCORE_DURATION = 180.0

# Permanent Character Cast:
#   ARTHUR (British Orbital Physicist) · NOVA (Female Android) · VIKTOR (Slavic Chief Industrial Engineer)
#   VELA (Red-Hair Orbital Heroine) · SOLA (Yellow-Hair Biosphere Heroine) · RYAN (Modern British Flight Director)
DIALOGUE = [
    ("vo_01_magma.mp3", [
        ("ARTHUR", "By year six fifty, Vesta's ring has grown Mars to zero point four two g at one point two zero AU without boiling it away — yet settling heat and ring glow still leave its surface a two-thousand-three-hundred-fifty-eight-Kelvin ocean of molten basalt. How do you cool a magma world in centuries instead of millennia?", 0.0),
    ]),
    ("vo_02_steam.mp3", [
        ("NOVA", "Rule number one: keep Mars one hundred percent dry until the mantle freezes solid. Drop water onto exposed lava and you trigger an opaque two-hundred-eighty-watt-per-square-meter steam greenhouse — trapping planetary heat for one point four million years.", 0.0),
    ]),
    ("vo_03_freeze.mp3", [
        ("RYAN", "Kept bone-dry under vacuum, bare glowing lava obeys the fourth power of temperature — blasting over two hundred eighty-seven kilowatts per square meter straight into space and freezing Mars's entire mantle solid in just three hundred thirty-five years.", 0.0),
    ]),
    ("vo_04_churn.mp3", [
        ("VIKTOR", "Waiting passively for solid basalt conduction to cool a one kilometer ocean floor would take nearly six thousand years. Instead, fusion powered autonomous excavators trench, crush, and overturn the top kilometer of dry rock — using just seventy six terawatts to cool Mars in sixty five years while sculpting continents and sea basins.", 0.0),
    ]),
    ("vo_05_filling.mp3", [
        ("VELA", "Once a one-kilometer cool crust seals the interior, Mars lowers its orbital Snowbank — two hundred ten quintillion kilograms of water crafted from Venus's carbon dioxide and Jupiter's hydrogen — filling forty-five percent of Mars with deep blue seas.", 0.0),
    ]),
    ("vo_06_mars.mp3", [
        ("SOLA", "Year eleven hundred: Mars stands reborn — point four two g gravity, one point two zero AU warm sunlight, breathable air, and terraced green coastlines stretching along forty-five-percent global oceans.", 0.0),
    ]),
    ("vo_07_titan.mp3", [
        ("ARTHUR", "Meanwhile, an optional masterstroke unfolds at Venus. Saturn's giant moon Titan loops between Jupiter and Venus every eight years, swinging past at twenty Venus radii to tug Venus and Mercury gently outward to zero point eight five AU — cutting Venus's shade from forty-seven down to twenty-seven percent.", 0.0),
    ]),
    ("vo_08_three.mp3", [
        ("NOVA", "Three living ocean worlds now orbit the Sun side by side — Earth, Venus, and Mars. With the Solar System rebuilt and Mercury's Forge free, humanity points its orbital rails outward toward Alpha Centauri.", 0.0),
    ]),
    ("vo_09_end.mp3", [
        ("SOLA", "Three living worlds around our Sun — and the whole galaxy still ahead.", 0.0),
    ]),
]

KEYFRAME_PROMPTS = {
    "cm_01": (
        931,
        "Sweeping photorealistic 70mm IMAX orbital wide shot of newly enlarged Mars glowing as a colossal 2,092 K dry magma ocean crisscrossed by dark cooling obsidian tectonic plates and glowing rivers of crimson-orange molten basalt against pitch-black starry vacuum. Zero clouds, zero steam, hard sci-fi planetary geology VFX, 16:9 widescreen, zero text.",
    ),
    "cm_02": (
        932,
        "Dramatic photorealistic 70mm IMAX orbital vista depicting the fatal steam-greenhouse trap: a superheated magma planet suffocated beneath impenetrable swirling thick white-amber steam clouds flashing with ferocious lightning, trapping planetary heat beneath a crushing runaway blanket. Hard sci-fi planetary science VFX, 16:9 widescreen, zero text.",
    ),
    "cm_03": (
        933,
        "Mesmerizing photorealistic 70mm IMAX low-orbit horizon panorama across bone-dry cooling Mars under crisp pitch-black starry vacuum. Vast jagged dark-basalt crust plates lock together over glowing deep-red lava fissures radiating fierce thermal light straight into empty space with zero atmosphere or steam. Hard sci-fi cinema, 16:9 widescreen, zero text.",
    ),
    "cm_04": (
        934,
        "Colossal photorealistic 70mm IMAX wide aerial vista of Dry Churn and Terrace on cooling Mars: legions of massive matte-black refractory ceramic-and-titanium autonomous bucket-wheel trenching excavators churn through glowing red-hot cracked basalt bedrock, carving sweeping geometric continental plateaus and deep terraced future ocean basins beneath pitch-black starry skies. Zero humans, 16:9 widescreen, zero text.",
    ),
    "cm_05": (
        939,
        "Breathtaking photorealistic 70mm IMAX high orbital vista looking across the curved dark-basalt horizon of newly cooled Mars: dozens of luminous white-cyan icy vapor contrails arc gracefully down from a sparkling silver orbital ice ring high in starry space, feeding cascading rivers and filling vast sculpted black-rock basins below with gleaming deep sapphire ocean water. Hard sci-fi planetary terraforming VFX, 16:9 widescreen, zero text.",
    ),
    "cm_06": (
        936,
        "Glorious photorealistic 70mm IMAX sunlit high-altitude aerial vista of fully terraformed living Mars: lush emerald-green terraced river valleys, dark sculpted coastal cliffs, snow-capped ancient volcanic peaks, crisp white cumulus clouds, and deep shimmering turquoise-sapphire oceans stretching to the curved planetary horizon. Hopeful hard sci-fi documentary cinema, 16:9 widescreen, zero text.",
    ),
    "cm_07": (
        937,
        "Epic photorealistic 70mm IMAX deep-space wide shot of The Great Shepherd: golden-orange atmospheric moon Titan gliding majestically past sunlit ocean-blue terraformed Venus and its copper-tinted moon Mercury along a wide gravity-tug flyby trajectory against pitch-black starry space. Monumental orbital mechanics VFX, 16:9 widescreen, zero text.",
    ),
    "cm_08": (
        1944,
        "Awe-inspiring photorealistic 70mm IMAX deep-space scale comparison panorama of three living ocean worlds lined up straight across pitch-black starry space at the exact same distance from the camera, NO perspective distortion. CENTER (largest planet): Earth, rich blue oceans, green and tan continents, swirling white clouds, with its small grey Moon beside it. LEFT (slightly smaller than Earth, 95 percent of Earth's diameter, NEVER larger than Earth): terraformed Venus, shimmering turquoise-blue oceans, olive-emerald island continents and gentle swirling white cloud bands, with its small copper-orange cratered moon Mercury beside it. RIGHT (noticeably smaller than both Earth and Venus, 60 percent of Earth's diameter): terraformed Mars, deep blue northern ocean and canyon seas covering half the globe, emerald-green coasts and valleys beside rust-ochre highlands, thin white clouds. Tiny bright golden twin stars of Alpha Centauri shining in the upper right distance. Crisp astronomical scale, 16:9 widescreen, zero text.",
    ),
}

TIMELINE = [
    Shot(
        "card", 3.5,
        lines=("BEATING THE 6,000-YEAR", "COOL-DOWN & TITAN'S TIDES"),
        subtitle="SEEDING THE UNIVERSE  ·  PART 4: REBORN WORLDS  ·  YEAR +650 -> +2,550",
        fade_in=0.5, fade_out=0.4,
        label="1. Cold Open Title Card",
    ),
    Shot(
        "visual", 8.0,
        clip_name="cm_01", still_name="cm_01.png", vo_name="vo_01_magma.mp3",
        banner_title="THE MAGMA PROBLEM  ·  YEAR +650",
        banner_sub="ENLARGED MARS GLOWS AT 2,358 K UNDER VACUUM",
        hud_lines=("MARS RADIUS: 3,940 KM · 0.420 G", "ORBIT LOCKED AT 1.200 AU"),
        hud_color="0xFFB347",
        ken_burns="zoom_in",
        label="2. The Magma Problem (ARTHUR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="cm_02", still_name="cm_02.png", vo_name="vo_02_steam.mp3",
        banner_title="RULE #1: NEVER ADD WATER EARLY",
        banner_sub="SIMPSON-NAKAJIMA STEAM GREENHOUSE TRAP",
        hud_lines=("STEAM CAP: 280 W/M2 MAX COOLING", "TRAPS HEAT FOR ~1.4 MILLION YEARS"),
        hud_color="0xFFB347",
        ken_burns="pan_right",
        label="3. The 1.4 Myr Steam Trap (NOVA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="cm_03", still_name="cm_03.png", vo_name="vo_03_freeze.mp3",
        banner_title="PHASE A: BARE T^4 FREEZE  ·  ~335 YR",
        banner_sub="BONE-DRY LAVA RADIATES 287+ KW/M2 TO SPACE",
        hud_lines=("MANTLE FREEZE TIME: ~335 YEARS", "ZERO STEAM · MAXIMUM RADIATION"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_out",
        label="4. Bare T^4 Mantle Freeze (RYAN)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="cm_04", still_name="cm_04.png", vo_name="vo_04_churn.mp3",
        banner_title="PHASE B: DRY CHURN & TERRACE  ·  ~76 TW",
        banner_sub="FUSION EXCAVATORS TURN OVER TOP 1 KM OF BASALT",
        hud_lines=("TOP 1 KM HEAT: ONLY 7.0 x 10^26 J", "COOLS IN ~65 YR (NOT 5,950 YR)"),
        hud_color="0xFFB347",
        ken_burns="pan_left",
        label="5. Active Dry Churn & Terrace (VIKTOR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="cm_05", still_name="cm_05.png", vo_name="vo_05_filling.mp3",
        banner_title="PHASE C: THE FILLING  ·  YEAR +1,050 -> +1,100",
        banner_sub="LOWERING MARS'S ORBITAL SNOWBANK",
        hud_lines=("WATER DELIVERED: 2.1 x 10^20 KG", "SEALED 1-KM COOL CRUST BELOW"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="6. The Filling of Mars (VELA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="cm_06", still_name="cm_06.png", vo_name="vo_06_mars.mp3",
        banner_title="MARS REBORN  ·  YEAR +1,100",
        banner_sub="TERRACED CONTINENTS & 45% GLOBAL OCEANS",
        hud_lines=("3,940 KM · 0.420 G · 1.200 AU", "BREATHABLE AIR · LIVING BIOSPHERE"),
        hud_color="0x57E389",
        ken_burns="pan_right",
        label="7. Mars Reborn (SOLA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="cm_07", still_name="cm_07.png", vo_name="vo_07_titan.mp3",
        banner_title="THE GREAT SHEPHERD  ·  YEAR +750 -> +2,550",
        banner_sub="TITAN LOOPS BETWEEN JUPITER & VENUS EVERY 8 YR",
        hud_lines=("20 R_VENUS PASSES -> 0.85 AU", "VENUS SHADE SHRINKS: 47% -> 27%"),
        hud_color="0xFFB347",
        ken_burns="zoom_out",
        label="8. Shepherd Titan Moves Venus (ARTHUR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="cm_08", still_name="cm_08.png", vo_name="vo_08_three.mp3",
        banner_title="THREE LIVING WORLDS  ·  ONWARD TO THE STARS",
        banner_sub="EARTH · VENUS · MARS -> ARC II: THE STAR RAIL",
        hud_lines=("SOL SYSTEM COMPLETE · FORGE FREE", "NEXT ARC: ALPHA CENTAURI RAIL"),
        hud_color="0x57E389",
        ken_burns="zoom_in",
        label="9. Three Living Worlds (NOVA)",
    ),
    Shot(
        "card", 4.2,
        vo_name="vo_09_end.mp3",
        lines=("THREE LIVING WORLDS.", "NOW FOR THE STARS."),
        subtitle="SEEDING THE UNIVERSE",
        main_title=True,
        fade_in=0.4, fade_out=0.6,
        label="10. End Title Card (SOLA)",
    ),
    Shot(
        "card", 4.5,
        lines=("SEEDING THE UNIVERSE",),
        subtitle="PART 4: BEATING THE 6,000-YEAR COOL-DOWN & TITAN'S TIDES  ·  CREATED WITH GEMINI NEON\n\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
        fade_in=0.5, fade_out=0.8,
        label="11. Closing Credit Card",
    ),
]
