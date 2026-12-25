"""Episode template: copy `videos/_template/` to `videos/<arc>/<slug>/` and edit.

Run:
  python3 -m pipeline.keyframes videos/<arc>/<slug>
  python3 -m pipeline.audio     videos/<arc>/<slug>
  python3 -m pipeline.assemble  videos/<arc>/<slug> --check
  python3 -m pipeline.assemble  videos/<arc>/<slug>
"""
from pipeline.assemble import Shot

SLUG = "template-episode"
SCORE_PRESET = "cosmic_am"   # "cosmic_am" | "jovian_dm" | "forge_cm"
SCORE_DURATION = 120.0

# Alternating voices per canon (2026-12-13): EMMA, AVA, ARIA, JENNY, ANDREW, BRIAN
DIALOGUE = [
    ("vo_01.mp3", [("EMMA", "Scene one narration goes here.", 0.0)]),
    ("vo_02.mp3", [("ANDREW", "Scene two alternating voice goes here.", 0.0)]),
]

KEYFRAME_PROMPTS = {
    "s01": (101, "Photorealistic 70mm IMAX hard sci-fi scene one, 16:9 widescreen, zero text."),
    "s02": (102, "Photorealistic 70mm IMAX hard sci-fi scene two, 16:9 widescreen, zero text."),
}

TIMELINE = [
    Shot(
        "card", 3.5,
        lines=("EPISODE TITLE",),
        subtitle="SEEDING THE UNIVERSE  ·  ARC I  ·  YEAR +100",
        fade_in=0.5, fade_out=0.4,
        label="1. Cold Open Title Card",
    ),
    Shot(
        "visual", 8.0,
        clip_name="s01", still_name="s01.png", vo_name="vo_01.mp3",
        banner_title="LOCATION  ·  YEAR +100",
        banner_sub="SHORT DESCRIPTIVE SUBTITLE",
        hud_lines=("KEY METRIC ONE", "KEY METRIC TWO"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="2. Scene One",
    ),
    Shot(
        "visual", 8.0,
        clip_name="s02", still_name="s02.png", vo_name="vo_02.mp3",
        banner_title="LOCATION TWO  ·  YEAR +150",
        banner_sub="SHORT DESCRIPTIVE SUBTITLE",
        hud_lines=("KEY METRIC ONE", "KEY METRIC TWO"),
        hud_color="0xFFB347",
        ken_burns="pan_right",
        label="3. Scene Two",
    ),
    Shot(
        "card", 4.5,
        lines=("SEEDING THE UNIVERSE",),
        subtitle="EPISODE TITLE  ·  CREATED WITH GEMINI NEON\nVideo: Google Flow\n\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
        fade_in=0.5, fade_out=0.8,
        label="4. Closing Credit Card",
    ),
]
