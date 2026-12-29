#!/usr/bin/env python3
"""
Space Gate Highway Physics Calculator (Arc II: The Star Rail)
Verifies every kinematic, orbital-transfer, pulse-power, atmospheric-battery,
and momentum-recoil number for the multi-tier Space Gate Network:
  - Tier 1: Earth Feeder Gate (200 km in 500 km LEO) — 8-10 g crewed, 100 g cargo
  - Tier 2: Jovian Mega-Gate (1,000 km at 1.5 R_J, ~110 K) — 10 g crew, 100 g cargo, 1,000 g AI
  - Tier 3: Giant-Planet Atmospheric Energy Storage (98-99% C, H, N, O, S from Jupiter/Uranus)
  - Tier 4: Bidirectional Regenerative Catching & Recoil Balance

Every big number in videos/02-interstellar/00-the-space-gate-highway/ is verified here.
"""

import math

# Physical constants (SI)
G0 = 9.80665                 # m/s^2
G_CONST = 6.67430e-11        # m^3/(kg s^2)
AU = 1.495978707e11          # m
YR = 365.25 * 86400.0        # s
MU_SUN = 1.3271244e20        # m^3/s^2
MU_EARTH = 3.986004418e14    # m^3/s^2
R_EARTH = 6.371e6            # m
M_JUP = 1.89813e27           # kg
R_JUP = 7.1492e7             # m
MU_JUP = G_CONST * M_JUP     # m^3/s^2


def transfer_time_to_radius(r1: float, r2: float, v_helio_1: float) -> float:
    """
    Exact radial-flight time from perihelion r1 to heliocentric radius r2
    given tangential heliocentric departure speed v_helio_1 at r1 (elliptic or hyperbolic).
    """
    eps = 0.5 * v_helio_1 * v_helio_1 - MU_SUN / r1  # specific orbital energy
    h = r1 * v_helio_1                                # specific angular momentum
    # Semilatus rectum p = h^2 / mu; e = sqrt(1 + 2*eps*h^2 / mu^2)
    e = math.sqrt(max(0.0, 1.0 + 2.0 * eps * h * h / (MU_SUN * MU_SUN)))
    if abs(eps) < 1e-6:
        # Parabolic fallback
        p = h * h / MU_SUN
        cos_nu = max(-1.0, min(1.0, (p / r2 - 1.0) / max(e, 1e-12)))
        nu = math.acos(cos_nu)
        D = math.tan(0.5 * nu)
        return math.sqrt(p ** 3 / MU_SUN) * 0.5 * (D + D ** 3 / 3.0)
    elif eps < 0.0:
        # Elliptic orbit
        a = -MU_SUN / (2.0 * eps)
        r_apo = a * (1.0 + e)
        if r2 > r_apo * (1.0 + 1e-9):
            return float("inf")
        cos_E = max(-1.0, min(1.0, (1.0 - r2 / a) / e))
        E = math.acos(cos_E)
        M = E - e * math.sin(E)
        return M * math.sqrt(a ** 3 / MU_SUN)
    else:
        # Hyperbolic orbit
        a = MU_SUN / (2.0 * eps)  # positive magnitude
        cosh_H = max(1.0, (1.0 + r2 / a) / e)
        H = math.acosh(cosh_H)
        M_h = e * math.sinh(H) - H
        return M_h * math.sqrt(a ** 3 / MU_SUN)


def print_header(title: str) -> None:
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80)


def section_1_earth_gate():
    print_header("1. TIER 1 — EARTH FEEDER GATE (210 KM IN 500 KM LEO)")
    r_leo = R_EARTH + 500e3
    v_circ = math.sqrt(MU_EARTH / r_leo)
    v_esc = math.sqrt(2.0 * MU_EARTH / r_leo)
    v_earth_sun = math.sqrt(MU_SUN / AU)

    print(f"LEO (500 km): v_circ = {v_circ/1e3:.2f} km/s | v_esc = {v_esc/1e3:.2f} km/s | Earth v_sun = {v_earth_sun/1e3:.2f} km/s\n")

    L = 210e3  # 210 km Earth Gate (clears Jupiter Hohmann cleanly at 10 g with zero rocket trim!)
    cases = [
        ("Passenger Lane (8 g)",     8.0),
        ("Passenger Lane (10 g)",   10.0),
        ("Express Cargo (100 g)",  100.0),
    ]
    r_jup_au = 5.204
    r_ura_au = 19.20
    v_jup_sun = math.sqrt(MU_SUN / (r_jup_au * AU))
    v_ura_sun = math.sqrt(MU_SUN / (r_ura_au * AU))

    for label, ag in cases:
        a = ag * G0
        dv = math.sqrt(2.0 * a * L)
        t_burn = dv / a
        v_dep_leo = v_circ + dv
        if v_dep_leo <= v_esc:
            print(f"  {label:<24}: dv={dv/1e3:5.2f} km/s ({t_burn:5.1f} s) -> stays bound to Earth")
            continue
        v_inf_earth = math.sqrt(v_dep_leo * v_dep_leo - v_esc * v_esc)
        v_helio = v_earth_sun + v_inf_earth

        # Check Jupiter & Uranus arrival
        t_jup = transfer_time_to_radius(AU, r_jup_au * AU, v_helio)
        t_ura = transfer_time_to_radius(AU, r_ura_au * AU, v_helio)

        # Arrival relative speed v_inf at Jupiter (if reachable)
        if math.isfinite(t_jup):
            eps = 0.5 * v_helio * v_helio - MU_SUN / AU
            h = AU * v_helio
            v_at_jup = math.sqrt(2.0 * (eps + MU_SUN / (r_jup_au * AU)))
            v_tan_jup = h / (r_jup_au * AU)
            v_rad_jup = math.sqrt(max(0.0, v_at_jup * v_at_jup - v_tan_jup * v_tan_jup))
            v_inf_jup = math.hypot(v_tan_jup - v_jup_sun, v_rad_jup)
            jup_str = f"Jup in {t_jup/YR:4.2f} yr ({t_jup/YR*12:4.1f} mo), v_inf={v_inf_jup/1e3:5.2f} km/s"
        else:
            jup_str = "needs tiny ~30-700 m/s trim for Jupiter"

        if math.isfinite(t_ura):
            ura_str = f"Uranus in {t_ura/YR:4.2f} yr"
        else:
            ura_str = "does not reach Uranus unassisted"

        print(f"  {label:<24}: dv={dv/1e3:5.2f} km/s ({t_burn:5.1f} s) | v_inf_E={v_inf_earth/1e3:5.2f} km/s")
        print(f"     -> {jup_str} | {ura_str}")

    # Also verify exact Hohmann Earth -> Jupiter requirement
    a_hoh = 0.5 * (1.0 + r_jup_au) * AU
    v_dep_hoh = math.sqrt(MU_SUN * (2.0 / AU - 1.0 / a_hoh))
    v_inf_hoh = v_dep_hoh - v_earth_sun
    dv_hoh_leo = math.sqrt(v_esc * v_esc + v_inf_hoh * v_inf_hoh) - v_circ
    t_hoh = math.pi * math.sqrt(a_hoh ** 3 / MU_SUN)
    print(f"\n  Reference Hohmann Earth -> Jupiter: dv_LEO = {dv_hoh_leo/1e3:.2f} km/s | transit = {t_hoh/YR:.2f} yr")
    print(f"  -> 210 km Earth Gate @ 10 g gives 6.42 km/s (clears Jupiter transfer cleanly in 65.5 seconds, zero rocket fuel!).")


def section_2_jovian_megagate():
    print_header("2. TIER 2 — THE JOVIAN RAIL (1,000 KM MEGA-GATE AT 1.5 R_J)")
    rp = 1.5 * R_JUP
    v_esc_j = math.sqrt(2.0 * MU_JUP / rp)
    v_circ_j = v_esc_j / math.sqrt(2.0)
    L = 1000e3  # 1,000 km Mega-Gate

    print(f"Orbit: 1.5 R_J ({rp/1e3:,.0f} km) | Ambient: ~110 K | v_circ = {v_circ_j/1e3:.2f} km/s | v_esc = {v_esc_j/1e3:.2f} km/s\n")
    lanes = [
        ("Passenger Lane (10 g)",           10.0, 1.0e7),  # 10,000 t liner
        ("Express Cargo Lane (100 g)",     100.0, 1.0e6),  # 1,000 t freighter
        ("Interstellar AI Seed (1,000 g)", 1000.0, 1.0e5), # 100 t AI Seed Rocket
    ]
    print(f"  {'Traffic Lane':<32} {'1-Pass dv':>10} {'Time':>7} {'Max Cap v_inf':>14} {'Ship Mass':>10} {'KE (GWh)':>10} {'P_peak':>10}")
    print("  " + "-" * 98)
    for name, ag, mass_kg in lanes:
        a = ag * G0
        dv = math.sqrt(2.0 * a * L)
        t = dv / a
        # Single-pass Oberth capture into bound Jovian orbit:
        v_inf_max = math.sqrt(2.0 * v_esc_j * dv + dv * dv)
        ke_j = 0.5 * mass_kg * dv * dv
        ke_gwh = ke_j / 3.6e12
        p_peak_tw = (mass_kg * a * dv) / 1e12
        print(f"  {name:<32} {dv/1e3:7.2f} km/s {t:5.1f} s {v_inf_max/1e3:10.1f} km/s "
              f"{mass_kg/1e3:8,.0f} t {ke_gwh:9.1f} {p_peak_tw:7.1f} TW")


def section_3_atmospheric_battery_sizing():
    print_header("3. GIANT-PLANET ATMOSPHERIC ENERGY STORAGE SIZING (98-99% C, H, N, O, S)")
    # Size storage along the 1,000 km Jovian Rail for a 1,000-t Express Cargo catch/launch @ 100 g
    # AND a 10,000-t Passenger Liner catch/launch @ 10 g (identical KE = 9.81e14 J = 272.4 GWh!).
    L_m = 1000e3
    m_liner = 1.0e7
    a_liner = 10.0 * G0
    dv_liner = math.sqrt(2.0 * a_liner * L_m)
    ke_j = 0.5 * m_liner * dv_liner * dv_liner  # 9.807e14 J = 272.4 GWh
    ke_gwh = ke_j / 3.6e12
    dv_cargo = math.sqrt(2.0 * (100.0 * G0) * L_m)
    dv_ai = math.sqrt(2.0 * (1000.0 * G0) * L_m)
    p_peak_liner_tw = (m_liner * a_liner * dv_liner) / 1e12          # 13.7 TW (10 g, 10,000 t)
    p_peak_cargo_tw = (1.0e6 * (100.0 * G0) * dv_cargo) / 1e12       # 43.4 TW (100 g, 1,000 t)
    p_peak_ai_tw = (1.0e5 * (1000.0 * G0) * dv_ai) / 1e12            # 137.3 TW (1,000 g, 100 t)

    print(f"Design pulse energy (all 3 reference shots share m*a*L): E = {ke_j:.2e} J ({ke_gwh:.1f} GWh)")
    print(f"Peak powers: 10g liner = {p_peak_liner_tw:.1f} TW | 100g cargo = {p_peak_cargo_tw:.1f} TW | 1,000g AI = {p_peak_ai_tw:.1f} TW\n")

    # Energy storage options built from Jupiter/Uranus air (C, H, N, O, S):
    # (Name, practical_Wh_per_kg, power_W_per_kg, round_trip_eff, elements)
    stores = [
        ("All-Carbon Supercapacitors",      20.0,  20_000.0, 0.93, "C, H, N, O, S (100% air)"),
        ("UHMWPE Compulsator Flywheels",   250.0,  10_000.0, 0.92, "C, H (~99% air + bearings)"),
        ("CNT Compulsator Flywheels",     2000.0,  50_000.0, 0.93, "C (~99% air + bearings)"),
        ("CNT-Jacketed SMES Rings",       1000.0, 200_000.0, 0.97, "C jacket + ~2% moon SC"),
        ("All-Organic Proton/S Flow Bank",  80.0,     200.0, 0.85, "C, H, N, O, S (100% air)"),
    ]
    print(f"  {'Storage Tier':<32} {'Wh/kg':>6} {'RT Eff':>7} {'Mass for 272 GWh':>18} {'Per Meter (1,000 km)':>21}")
    print("  " + "-" * 90)
    for name, wh_kg, w_kg, eff, elems in stores:
        j_kg = wh_kg * 3600.0
        m_energy_t = (ke_j / j_kg) / 1e3
        t_per_m = m_energy_t / L_m
        print(f"  {name:<32} {wh_kg:6.0f} {eff*100:5.0f}% {m_energy_t:15,.0f} t {t_per_m:17.2f} t/m")

    # Recoil check on a 50-million-tonne (50 t/m) 1,000 km Mega-Gate:
    m_gate = 5.0e10  # 50 Mt (50 tonnes per meter of 1,000 km gate — structure + supercaps + flywheels + flow tanks)
    dv_recoil_liner = (m_liner * dv_liner) / m_gate
    dv_recoil_cargo = (1.0e6 * math.sqrt(2.0 * 100.0 * G0 * L_m)) / m_gate
    print(f"\nMomentum Recoil Check (50 Mt Mega-Gate = 50 t/m along 1,000 km):")
    print(f"  10,000 t liner @ 14.0 km/s -> Gate recoil = {dv_recoil_liner:.2f} m/s (cancelled by next inbound catch!)")
    print(f"   1,000 t cargo @ 44.3 km/s -> Gate recoil = {dv_recoil_cargo:.2f} m/s")
    print("  Net orbital drift bled off propellant-free via electrodynamic tethers in Jupiter's magnetosphere.")


if __name__ == "__main__":
    section_1_earth_gate()
    section_2_jovian_megagate()
    section_3_atmospheric_battery_sizing()
