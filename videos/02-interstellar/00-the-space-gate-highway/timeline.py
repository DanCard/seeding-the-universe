"""Arc II, Part 0: THE SPACE GATE HIGHWAY (From Earth Orbit to the Stars).

Run from /home/dcar/projects/seeding-the-universe:
  python3 -m pipeline.keyframes videos/02-interstellar/00-the-space-gate-highway
  python3 -m pipeline.audio     videos/02-interstellar/00-the-space-gate-highway
  python3 -m pipeline.assemble  videos/02-interstellar/00-the-space-gate-highway
"""
from pipeline.assemble import Shot

SLUG = "00-the-space-gate-highway"
SCORE_PRESET = "jovian_dm"
SCORE_DURATION = 185.0

# Permanent Character Cast:
#   LYRA (Blonde Albedo Lineage Courier) · VIKTOR (Slavic Chief Industrial Engineer — NO hyphens!)
#   ARTHUR (British Orbital Physicist) · NOVA (Female Android) · RYAN (Modern British Flight Director)
DIALOGUE = [
    ("vo_01_earth_gate.mp3", [
        ("LYRA", "Forget burning mountains of rocket fuel just to leave home. Two hundred ten kilometers long in sunlit Earth orbit, our first Space Gate punches a finless passenger liner at ten gees for sixty-five seconds — firing it straight toward Jupiter with zero onboard fuel.", 0.0),
    ]),
    ("vo_02_cargo_100g.mp3", [
        ("VIKTOR", "Right beside the crewed track runs the hundred gee freight lane for non living cargo. In twenty one seconds, unmanned industrial pods hit twenty kilometers per second, slashing the trip from Earth to Jupiter from nearly three years down to under seven months.", 0.0),
    ]),
    ("vo_03_catch_problem.mp3", [
        ("ARTHUR", "There is just one catch — literally. Ships launched by Earth's gate carry almost zero braking propellant. Crossing hundreds of millions of kilometers, they must thread a one-thousand-kilometer Mega-Gate orbiting Jupiter, where stopping a ship dumps tens of terawatts in seconds.", 0.0),
    ]),
    ("vo_04_air_batteries.mp3", [
        ("NOVA", "You cannot haul billions of tonnes of lithium batteries from Earth. Instead, Dippers skim carbon, hydrogen, nitrogen, oxygen, and sulfur straight from Jupiter and Uranus's clouds — weaving pitch-black carbon-nanotube trusses, all-carbon supercapacitors, organic sulfur flow batteries, and counter-rotating flywheels.", 0.0),
    ]),
    ("vo_05_regen_catch.mp3", [
        ("VIKTOR", "When an inbound freighter slams into the cryo cold Jovian Rail, magnetic coils brake it cleanly at one hundred gees. Over ninety percent of its kinetic energy flows straight back into trackside carbon supercapacitors and spinning carbon nanotube flywheels, recharging the gate from the catch itself.", 0.0),
    ]),
    ("vo_06_bidirectional.mp3", [
        ("RYAN", "Every incoming catch pays both the electricity bill and the momentum recoil for the next outgoing launch. Inbound traffic from Earth and Uranus charges Jupiter's Mega-Gate, while electrodynamic tethers pushing against Jupiter's magnetic field bleed off any leftover orbital drift for free.", 0.0),
    ]),
    ("vo_07_interstellar.mp3", [
        ("LYRA", "Fully charged by Solar System traffic, the Jovian Rail reverses polarity for the stars — firing hardened AI Seed Rockets at one thousand gees ahead to build our sister gate, then launching rare ten-gee crewed Spear Ships onto fusion runs across the dark between suns.", 0.0),
    ]),
    ("vo_08_centauri_hook.mp3", [
        ("NOVA", "Light-years away, the AI-built Centauri Rail catches the arriving liner over an amethyst ringed giant — charging its own batteries for the voyage home. The highway runs like clockwork... until the day a Mega-Gate goes dark with an inbound ship already committed to the barrel.", 0.0),
    ]),
    ("vo_09_end.mp3", [
        ("ARTHUR", "Catch one ship — and its own momentum launches the next across the stars.", 0.0),
    ]),
]

KEYFRAME_PROMPTS = {
    "sg_01": (
        2001,
        "Sweeping photorealistic 70mm IMAX orbital wide shot of a sleek 210-kilometer silver-and-obsidian electromagnetic Space Gate hovering in sunlit low Earth orbit above Earth's glowing blue oceans and crisp white cloud swirls: a completely smooth finless cylindrical spacecraft with zero protruding wings races down the gate's glowing electric-cyan maglev ring track toward deep starry space. Hard sci-fi aerospace engineering VFX, 16:9 widescreen, zero text.",
    ),
    "sg_02": (
        2002,
        "Dynamic photorealistic 70mm IMAX close-range orbital tracking shot along the muzzle of Earth's sunlit electromagnetic Space Gate: a streamlined finless titanium-and-carbon unmanned cargo cylinder blasts out of the glowing cyan-white superconducting accelerator coils at blistering 100-g speed, trailing razor-sharp luminous blue electromagnetic sparks with Earth's curved sunlit blue horizon glowing below. Hard sci-fi VFX, 16:9 widescreen, zero text.",
    ),
    "sg_03": (
        2003,
        "Dramatic photorealistic 70mm IMAX deep-space telephoto vista: in the foreground, a solitary tiny sunlit finless silver cylindrical liner coasts silently across pitch-black starry void toward colossal swirling ochre-and-cream banded Jupiter filling the distance; aligned straight ahead of the ship stretches a razor-straight shimmering cyan-lit orbital needle — the 1,000-kilometer Jovian Mega-Gate floating above Jupiter's horizon. Hard sci-fi cinematography, 16:9 widescreen, zero text.",
    ),
    "sg_04": (
        2004,
        "Awe-inspiring photorealistic 70mm IMAX orbital industrial vista above swirling cyan-blue and banded gas-giant cloud decks: sleek dark-carbon Dipper scoop craft skim luminous golden atmospheric gas streams upward toward colossal orbital fabricators weaving pitch-black carbon-nanotube trusses, massive glowing cylindrical counter-rotating flywheel rings, and giant translucent polymer flow-battery tank banks in crisp starry space. Hard sci-fi megastructure VFX, 16:9 widescreen, zero text.",
    ),
    "sg_05": (
        2005,
        "Thrilling photorealistic 70mm IMAX camera looking straight along the open truss interior of the cryo-frosted 1,000-kilometer obsidian Jovian Mega-Gate: a sleek finless cylindrical freighter decelerates through dazzling electric-cyan regenerative braking coils while massive trackside counter-rotating black carbon-nanotube flywheel rings and supercapacitor pods ignite with bright surging gold-and-cyan charge rings, Jupiter's huge stormy bands curving past outside. 16:9 widescreen, zero text.",
    ),
    "sg_06": (
        2006,
        "Grand photorealistic 70mm IMAX panoramic orbital wide shot of the colossal 1,000-kilometer obsidian-and-cyan Jovian Mega-Gate suspended in orbit above Jupiter's immense sunlit swirling ochre, rust, and ivory cloud bands: two luminous opposite-direction ship streaks pass along parallel accelerator tracks while delicate shimmering blue-violet aurora filaments glow along thin electrodynamic tethers dipping toward Jupiter's magnetic field. Hard sci-fi megastructure VFX, 16:9 widescreen, zero text.",
    ),
    "sg_07": (
        2007,
        "Iconic photorealistic 70mm IMAX launch spectacle: the entire 1,000-kilometer obsidian Jovian Mega-Gate erupts in sequential pulsing waves of dazzling electric-cyan and white light along its superconducting rings as a gleaming finless cylindrical interstellar Spear Ship rockets out of the muzzle into deep starry blackness, colossal swirling Jupiter illuminated majestically behind it. Epic hard sci-fi cinematography, 16:9 widescreen, zero text.",
    ),
    "sg_08": (
        2008,
        "Breath-taking photorealistic 70mm IMAX deep-space vista in Alpha Centauri: a completely smooth spotless amethyst-indigo and silver-pearl ringed gas giant with zero storm eye and a single backlit luminous ice-cyan planetary ring floats beneath twin golden-white suns; in the foreground, a slender glowing 1,000-kilometer Centauri Rail orbital accelerator catches an arriving finless cylindrical Spear Ship in a crisp ribbon of bright cyan regenerative braking light. Hard sci-fi VFX, 16:9 widescreen, zero text.",
    ),
}

TIMELINE = [
    Shot(
        "card", 3.5,
        lines=("THE SPACE GATE HIGHWAY", "EARTH ORBIT TO THE STARS"),
        subtitle="SEEDING THE UNIVERSE  ·  ARC II, PART 0: THE STAR RAIL",
        fade_in=0.5, fade_out=0.4,
        label="1. Cold Open Title Card",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sg_01", still_name="sg_01.png", vo_name="vo_01_earth_gate.mp3",
        banner_title="TIER 1: EARTH FEEDER GATE  ·  210 KM",
        banner_sub="10 G PASSENGER LANE · ZERO ONBOARD FUEL",
        hud_lines=("EXIT SPEED: 6.42 KM/S IN 65.4 SEC", "DIRECT TO JUPITER TRANSFER (2.08 YR)"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="2. Earth Feeder Gate 10 g Launch (LYRA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sg_02", still_name="sg_02.png", vo_name="vo_02_cargo_100g.mp3",
        banner_title="EXPRESS FREIGHT LANE  ·  100 G",
        banner_sub="UNMANNED CARGO PODS · 20.3 KM/S IN 21 SEC",
        hud_lines=("EARTH -> JUPITER: 6.8 MONTHS", "EARTH -> URANUS: 2.3 YEARS"),
        hud_color="0xFFB347",
        ken_burns="pan_right",
        label="3. 100 g Express Cargo Lane (VIKTOR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sg_03", still_name="sg_03.png", vo_name="vo_03_catch_problem.mp3",
        banner_title="THE NO-BRAKES CATCH PROBLEM",
        banner_sub="COASTING AT 39 KM/S WITH ZERO BRAKING FUEL",
        hud_lines=("TARGET: 1,000-KM JOVIAN MEGA-GATE", "BRAKING PULSE: 14 -> 43 TERAWATTS"),
        hud_color="0xFFB347",
        ken_burns="zoom_in",
        label="4. The No-Brakes Catch Problem (ARTHUR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sg_04", still_name="sg_04.png", vo_name="vo_04_air_batteries.mp3",
        banner_title="BATTERIES BUILT FROM GIANT-PLANET AIR",
        banner_sub="98% C, H, N, O, S (JUPITER & URANUS) · <2% MOON METAL",
        hud_lines=("ALL-CARBON SUPERCAPS + SULFUR FLOW BANKS", "COUNTER-ROTATING CNT FLYWHEELS"),
        hud_color="0x5CE1E6",
        ken_burns="pan_left",
        label="5. Batteries Built From Giant-Planet Air (NOVA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sg_05", still_name="sg_05.png", vo_name="vo_05_regen_catch.mp3",
        banner_title="REGENERATIVE CATCH  ·  272 GWH",
        banner_sub="DECELERATING SHIPS RECHARGE THE MEGA-GATE",
        hud_lines=("100 G CARGO CATCH: 45.2 SEC", "93-97% KINETIC ENERGY RECOVERED"),
        hud_color="0x57E389",
        ken_burns="zoom_out",
        label="6. Regenerative Catch Recharging Flywheels (VIKTOR)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sg_06", still_name="sg_06.png", vo_name="vo_06_bidirectional.mp3",
        banner_title="THE BIDIRECTIONAL BALANCE",
        banner_sub="EVERY CATCH PAYS THE ENERGY & RECOIL OF A LAUNCH",
        hud_lines=("50 MT GATE RECOIL: 0.9 - 2.8 M/S", "JUPITER MAGNETOSPHERE TETHER TRIM"),
        hud_color="0x5CE1E6",
        ken_burns="pan_right",
        label="7. Bidirectional Energy & Recoil Balance (RYAN)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sg_07", still_name="sg_07.png", vo_name="vo_07_interstellar.mp3",
        banner_title="THE JOVIAN RAIL  ·  TO THE STARS",
        banner_sub="1,000 KM CRYO-COLD ACCELERATOR AT 1.5 R_J (~110 K)",
        hud_lines=("AI SEED PODS (1,000 G): 140 KM/S", "CREWED SPEAR SHIPS (10 G): 14 KM/S BOOST"),
        hud_color="0xFFB347",
        ken_burns="zoom_in",
        label="8. Interstellar Leap From The Jovian Rail (LYRA)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="sg_08", still_name="sg_08.png", vo_name="vo_08_centauri_hook.mp3",
        banner_title="CATCH AT ALPHA CENTAURI  ·  4.34 LY",
        banner_sub="THE CENTAURI RAIL · NEXT: WHEN A MEGA-GATE GOES DARK",
        hud_lines=("AI-BUILT SISTER GATE RECHARGES ON CATCH", "ACTION EPISODE NEXT"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_out",
        label="9. Catch at Alpha Centauri & Action Hook (NOVA)",
    ),
    Shot(
        "card", 4.2,
        vo_name="vo_09_end.mp3",
        lines=("CATCH ONE SHIP.", "LAUNCH THE NEXT."),
        subtitle="SEEDING THE UNIVERSE",
        main_title=True,
        fade_in=0.4, fade_out=0.6,
        label="10. End Title Card (ARTHUR)",
    ),
    Shot(
        "card", 4.5,
        lines=("SEEDING THE UNIVERSE",),
        subtitle="ARC II, PART 0: THE SPACE GATE HIGHWAY  ·  CREATED WITH GEMINI NEON\n\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
        fade_in=0.5, fade_out=0.8,
        label="11. Closing Credit Card",
    ),
]
