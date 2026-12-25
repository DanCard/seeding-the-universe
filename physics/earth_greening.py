#!/usr/bin/env python3
"""Hard-physics engineering analysis for Arc 0 (Earth Reborn):
Terraforming Earth's deserts — excavating the Sahara to create an inland sea
while melting/sintering the excavated sand into new ocean islands & tall cities.

Run:  python3 physics/earth_greening.py

Computes:
  1. Natural below-sea-level Saharan depressions (Qattara, Chott el-Djerid) vs.
     engineered Sahara Inland Sea (500,000 to 2,000,000 km^2).
  2. Excavated sand/rock volume & mass, island area built on the Atlantic
     continental shelf (200 m depth) vs. deep ocean (3,500 m depth), and exact
     Archimedes sea-level balance (offsetting global sea-level rise!).
  3. Thermal & energy budget: 100% full glass-melting vs. 10% sintered/fused
     seawall & bedrock-foundation shell + compacted sand core (keeping global
     waste heat negligible << 0.1 W/m^2!).
  4. Evaporation rate, atmospheric water vapor added (vs. the Nile River),
     salinity flushing requirement (so the Sahara Sea stays living ocean, not
     a Dead Sea salt pan!), and Amazon phosphorus dust-bridge replacement.
"""
import math

YEAR = 3.15576e7
A_EARTH = 5.10072e14        # m^2
A_OCEAN = 3.619e14          # m^2 (71% of Earth)
P_SOLAR_EARTH = 1.22e17     # W absorbed sunlight on Earth (~240 W/m^2)
RHO_SAND = 2000.0           # kg/m^3 bulk sand/sandstone
RHO_FUSED = 2400.0          # kg/m^3 fused silica/basalt glass-stone
# SiO2 melting energy: c_p ~ 1,000 J/(kg*K) * 1,700 K + L_f ~ 1.4e5 J/kg = 1.84 MJ/kg
E_MELT_SIO2 = 1.84e6        # J/kg
NILE_FLOW_KM3_YR = 84.0     # km^3/yr


def hr(title):
    print(f"\n=== {title} " + "=" * max(4, 74 - len(title)))


hr("1. Sahara Inland Sea Scales & Excavated Sand Budgets")
# Compare 3 engineered Sahara Sea footprints:
#   - Natural depressions only (Qattara + Chotts): ~35,000 km^2, already below sea level!
#   - Medium Inland Sea: 500,000 km^2 (larger than Caspian Sea, 371k km^2)
#   - Great Sahara Sea: 1,000,000 km^2 (~11% of Sahara, 40% of Mediterranean)
#   - Mega Sahara Sea:  2,000,000 km^2 (~22% of Sahara, ~80% of Mediterranean)
# Mean plateau elevation of targeted lower Sahara basins ~200 m; excavate to depth_below_sl!
print(f"{'Scenario':<24} {'Area (km2)':>11} {'Depth(-SL)':>11} {'Excav Vol':>12} {'Mass (kg)':>11} {'Net SL Shift':>13}")
scenarios = [
    ("Natural Depressions",   35_000,  50,    0.0),    # already below sea level (only canal cut)
    ("Medium Sahara Sea",    500_000, 100,  200.0),    # cut 200 m above SL + 100 m below SL = 300 m
    ("Great Sahara Sea",   1_000_000, 150,  200.0),    # cut 200 m above SL + 150 m below SL = 350 m
    ("Zero-SL-Rise Sea",   1_000_000, 400,  200.0),    # exact Archimedes balance: 0.667*(200+400) = 400 m!
    ("Mega Sahara Sea",    2_000_000, 150,  200.0),    # cut 200 m above + 150 m below = 350 m
]
for name, area_km2, d_below, h_above in scenarios:
    area_m2 = area_km2 * 1e6
    v_excav_m3 = area_m2 * (h_above + d_below) if h_above > 0 else 5e10  # canal only for natural
    m_excav = v_excav_m3 * RHO_SAND
    # Water volume drawn INTO the new Sahara Sea basin (reduces global ocean level):
    v_basin_m3 = area_m2 * d_below
    # Solid volume dumped INTO the ocean (displaces seawater, raising sea level; compacted ~0.85x bulk):
    v_displaced_m3 = v_excav_m3 * (RHO_SAND / RHO_FUSED)
    # Net ocean volume change: (displaced by submerged island base) - (drawn into Sahara Sea)
    # Assume 80% of island volume sits underwater and 20% rises above sea level:
    v_net_ocean = 0.80 * v_displaced_m3 - v_basin_m3
    sl_shift_m = v_net_ocean / A_OCEAN
    print(f"{name:<24} {area_km2:>11,} {d_below:>8d} m {v_excav_m3/1e9:>9,.0f}km3 {m_excav:>10.2e} {sl_shift_m:>+11.2f} m")

hr("2. Ocean Islands Built from Great Sahara Sea (1,000,000 km^2, 350 m Cut)")
area_sea_m2 = 1_000_000 * 1e6
v_excav = area_sea_m2 * 350.0           # 3.50e14 m^3 (350,000 km^3)
m_excav = v_excav * RHO_SAND            # 7.00e17 kg
v_dense = m_excav / RHO_FUSED           # 2.92e14 m^3 (291,667 km^3 compacted/fused rock)
print(f"Excavated sand & sandstone: {v_excav/1e9:,.0f} km^3 ({m_excav:.2e} kg) -> compacted rock {v_dense/1e9:,.0f} km^3")
print("  (Context: 450,000x LESS mass than Mars's Unmaking!)")
for label, depth_m, freeboard_m in [
    ("Shallow Atlantic shelf (100 m water + 40 m land)",  100, 40),
    ("Outer continental shelf (200 m water + 50 m land)", 200, 50),
    ("Mid-Atlantic seamounts (1,000 m water + 50 m land)", 1000, 50),
    ("Deep abyssal ocean (3,500 m water + 50 m land)",    3500, 50),
]:
    island_km2 = (v_dense / (depth_m + freeboard_m)) / 1e6
    # Tall-city population capacity at Manhattan-style high-rise density (~25,000/km^2) on just 5% of island land
    pop_b = island_km2 * 0.05 * 25_000 / 1e9
    print(f"  {label:<52s}: {island_km2:>10,.0f} km^2 (5% tall cities -> {pop_b:5.1f}B people!)")

# Exact Archimedes sea-level balance:
#   Submerged island volume = f_sub * (RHO_SAND/RHO_FUSED) * A * (h_above + d_below)
#   Basin seawater drawn in = A * d_below
#   Setting equal: f_sub * (5/6) * (200 + d_below) = d_below
#   - For f_sub = 0.80 (200 m shelf + 50 m land): d_below = 400 m -> exact 0.00 m sea-level shift!
#   - For f_sub = 0.50 (60 m shallow shelf + 60 m land): d_below = 143 m -> exact 0.00 m sea-level shift!
print("\nArchimedes Sea-Level Tuning (for 200 m average Sahara plateau cut):")
print("  Outer shelf (200 m water + 50 m land, 80% submerged):")
print("    At 150 m Sahara Sea depth -> net global sea level +0.23 m.")
print("    At 400 m Sahara Sea depth -> net global sea level  0.00 m (exact Archimedes balance!).")
print("  Shallow shelf (60 m water + 60 m land, 50% submerged):")
print("    At 143 m Sahara Sea depth -> net global sea level  0.00 m (zero sea-level rise!).")

hr("3. Energy & Waste-Heat Check: 100% Melted Glass vs. 10% Fused-Shell Islands")
e_melt_100 = m_excav * E_MELT_SIO2
e_melt_10 = 0.10 * e_melt_100
# Plus mechanical excavation + horizontal transport (~500 km @ 100 J/kg-km friction/rail ~ 5e4 J/kg):
e_haul = m_excav * 5.0e4
print(f"Mechanical excavation & 500-km rail/conveyor haul: {e_haul:.2e} J "
      f"({e_haul/(100*YEAR):.2e} W over 100 yr = {e_haul/(100*YEAR)/1e12:.1f} TW)")
print("\nMelting energy & Earth climate waste-heat check:")
for frac_label, e_val in [
    ("100% melted glass/basalt", e_melt_100),
    (" 10% fused armor-shell + bedrock city piers (90% compacted sand core)", e_melt_10),
]:
    print(f"  [{frac_label}] -> E = {e_val:.2e} J:")
    for yrs in (20, 50, 100, 200):
        P = e_val / (yrs * YEAR)
        flux = P / A_EARTH
        print(f"    Over {yrs:3d} yr: P = {P:.2e} W ({P/1e12:7.1f} TW) -> global heat load = {flux:5.2f} W/m^2")
print("  VERDICT: Melting 100% in 20 yr dumps +4.0 W/m^2 (strong greenhouse equivalent -> too hot!).")
print("  Sintering/melting a 10% fused silica/basalt armor shell & deep foundation piers for tall cities")
print("  over 50-100 yr takes only 41-82 TW and adds just 0.08-0.16 W/m^2 (thermally negligible on Earth!).")

hr("4. Evaporation, Salinity Flushing & Amazon Phosphorus Balance")
evap_m_yr = 2.2                 # m/yr (similar to Mediterranean/Red Sea)
evap_km3_yr = 1_000_000 * (evap_m_yr / 1e3)   # 2,200 km^3/yr!
# Salinity check: ocean is 35 ppt; to keep the Sahara Sea a healthy <40 ppt living ocean
# (like the Red Sea, NOT a lifeless 340 ppt Dead Sea!), we need a two-way exchange canal
# (like the Strait of Gibraltar!): inflow Q_in = evap * S_out / (S_out - S_in)
s_in, s_out = 35.0, 40.0
q_in_km3_yr = evap_km3_yr * s_out / (s_out - s_in)
q_out_km3_yr = q_in_km3_yr - evap_km3_yr
q_in_sv = (q_in_km3_yr * 1e9) / YEAR / 1e6   # Sverdrups (1 Sv = 10^6 m^3/s; Gibraltar is ~0.8 Sv!)

print(f"Great Sahara Sea (1,000,000 km^2) evaporation (~{evap_m_yr} m/yr):")
print(f"  Fresh water vapor pumped into air: {evap_km3_yr:,.0f} km^3/yr ({evap_km3_yr/NILE_FLOW_KM3_YR:.1f}x the Nile River!)")
print(f"  CRITICAL BIOLOGY CHECK — Salinity Flushing (to avoid a Dead Sea):")
print(f"    To hold salinity <= 40 ppt (coral/fish/kelp paradise like the Red Sea), a deep two-way")
print(f"    Atlantic/Mediterranean strait must exchange {q_in_sv:.2f} Sv inflow ({q_in_km3_yr:,.0f} km^3/yr)")
print(f"    and {q_out_km3_yr*1e9/YEAR/1e6:.2f} Sv dense saline outflow — smaller than the Strait of Gibraltar (~0.8 Sv)!")
print("  CRITICAL ECOLOGY CHECK — Amazon Phosphorus Bridge:")
print("    Windblown Sahara dust (~180 Mt/yr) delivers ~22,000 t/yr of phosphorus to the Amazon.")
print("    Greening the Sahara cuts that dust -> the Steward offsets it trivially (22 kt/yr P is")
print("    <0.05% of current global fertilizer production) while unlocking millions of km^2 of new life!")
