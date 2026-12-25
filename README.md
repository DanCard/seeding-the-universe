# SEEDING THE UNIVERSE

A hard-science sci-fi video series and shared universe about **extending life across the cosmos**—starting by greening Earth's deserts into living seas and ocean islands, then remaking our Solar System, building bidirectional superconducting **Star Rails** between nearby stars, and carrying biology across the Milky Way and deep cosmic time.

## Cosmic Ladder Structure

```text
seeding-the-universe/
├── AGENTS.md                        # Rules for AI agents working in this repo
├── COPYRIGHT.md                     # All rights reserved (© 2026 Daniel Cardenas)
├── canon/                           # Single source of truth (owner-approved only)
│   ├── decisions.md                 # Unified dated decisions log across all arcs
│   └── glossary.md                  # Shared names across Earth, Solar, Interstellar, and Galactic arcs
├── plans/                           # Master roadmaps & priority governance
│   └── terraforming-the-universe.md # 4-Arc Cosmic Ladder plan, timelines & competing-priority matrix
├── stories/                         # Character & Action Bible + multi-arc story outlines
│   ├── character-and-action-bible.md # Albedo Lineage visual anchors, rivals & action pacing rules
│   └── series-outline.md            # 4-Arc episode action outline (Sola -> Vela -> Lyra -> Rhea)
├── physics/                         # Runnable Python scripts backing every big number
│   ├── earth_greening.py            # Arc 0: Sahara Inland Sea, fused-sand islands, salinity & Amazon P
│   ├── mercury_rock_mars.py         # Coupled Mercury mass-driver & Mars braking spiral
│   ├── orbital_sandbag_ring.py      # Vesta-seeded Passive Orbital Sandbag Ring at Mars
│   ├── hot_mars.py                  # Dry magma T^4 + active Dry Churn & Terrace cooling
│   ├── ganymede_mass_accel_plan.py  # Alternative Ganymede self-propelled crash & Ocean Moon
│   ├── venus_fast.py                # Venus L1 Shade, CO2 snow, seas, and Titan Shepherd
│   └── interstellar_physics.py      # 650 AU SGL recon, Jovian/Centauri/Sirius Rails, 0.70c-0.95c ships
├── pipeline/                        # ONE shared video/audio/keyframe production engine
│   ├── __init__.py
│   ├── assemble.py                  # 1080p 24fps assembler (banners, HUDs, 20%/50% watermarks, archiving)
│   ├── audio.py                     # Alternating edge-tts narration + synth score beds
│   └── keyframes.py                 # Local Qwen-Image-2.1 Turbo (Strix Halo ROCm) keyframe helper
└── videos/                          # Self-contained folder PER video, grouped by cosmic scale
    ├── _template/                   # Copy this folder to start any new episode cleanly
    ├── 00-earth-reborn/             # Arc 0: Earth Reborn (Sahara Sea, fused-sand megacity islands, greening deserts)
    ├── 01-solar-system/             # Arc I: Home System (Mars, Venus, Mercury, Jovian moons)
    ├── 02-interstellar/             # Arc II: Nearby Stars (SGL recon, Jovian/Centauri/Sirius Rails)
    └── 03-galactic-deep-time/       # Arc III: Milky Way & Deep Time (red dwarfs, starlifting, deep time)
```

## Predecessor R&D Archives

This unified workspace builds on two earlier prototype repositories (kept intact as historical R&D archives):
- `../terraform-venus-mars` (*THE LONG GARDEN* — early Mars/Venus physics, MOLA data, trailer, *First Shot at the Terminator*, *Gravity Is Free*, *The Ganymede Drop*)
- `../colonize-other-solar-systems` (*THE STAR RAIL* — early interstellar physics, 4K Alpha Centauri canon keyframe, trailer)

## Quick Start

```bash
# Run any physics verification script
python3 physics/orbital_sandbag_ring.py
python3 physics/interstellar_physics.py

# Check or assemble any episode (once created inside videos/<arc>/<slug>/)
python3 -m pipeline.assemble videos/01-solar-system/<slug> --check
python3 -m pipeline.assemble videos/01-solar-system/<slug>
```
