# Mercury Forge Thermal Physics: Dyson Swarm, Two-Stage Orbital Accelerator & Rejected Alternatives

*Canon reference note · Created 2026-12-29 · Backed by `physics/mercury_rock_mars.py` and `canon/decisions.md`.*

---

## 1. Why the `11.3 ZW` Forge Is an Orbital Dyson Swarm (Not Surface Panels)

Mercury's `11.3 ZW` (`1.131 × 10²² W`) Solar Forge powers the 500-year coupled move of Mercury (`0.387 → 0.723 AU`) and Mars (`1.524 → 1.200 AU`) by firing `4.29 × 10²² kg` (`13.0%` of Mercury) retrograde at `108.4 → 74.3 km/s`.

- **Solar flux at Mercury:** `9,088 W/m²` orbital mean at `0.387 AU` (**`6.68×`** Earth's `1,361 W/m²`); `14,395 W/m²` at perihelion `0.3075 AU` (**`10.58×`** Earth).
- **Sunlight hitting Mercury's disk:** Mercury's cross-section ($\pi R^2 = 1.87 \times 10^{13}\text{ m}^2$) intercepts only **`1.70 × 10¹⁷ W` (`0.00017 ZW`)**—**`66,544×` smaller** than `11.3 ZW`.
- **Orbital Dyson swarm sizing:** `11.31 ZW` is `2.95 × 10⁻⁵ L_Sun` (`0.003%` of solar output). At `30%` conversion efficiency (`~0.0098%` of a Dyson sphere) at `0.387 AU`, the collector area is **`4.15 × 10¹⁸ m²`**—millions of independent thin-film free-flying collectors launched off Mercury's shallow `4.25 km/s` gravity well (never a single monolithic mirror focused on one point).
  - At `10 g/m²` aluminum foil: **`4.15 × 10¹⁶ kg`** (`0.000013%` of Mercury, roughly one `30 km` asteroid).
  - At `1 kg/m²` heavy PV/beaming structures: **`4.15 × 10¹⁸ kg`** (`0.00126%` of Mercury).
- **Why Mercury's `400 °C` dayside isn't the real thermal problem:** Mercury has **zero atmosphere** (zero convective heating) and a **`0.03°`** axial tilt. A thin reflective multi-layer foil sunshade (the same principle Parker Solar Probe uses at `0.046 AU`, where sunlight is `~70×` hotter than Mercury) drops shaded hardware to cryogenic temperatures. Mercury's night side sits at `~100 K` (`-173 °C`) for 88 Earth days, its permanently shadowed polar craters sit at `40–100 K` (holding billions of tonnes of water ice), and digging `1–2 m` underground eliminates day/night temperature swings.

---

## 2. The Real Thermal Wall: Surface Mass-Driver Waste Heat (`3,398 K`)

Even though *sunlight* is easily shaded, **waste heat from firing `11.3 ZW` of rock directly from Mercury's surface** breaks thermodynamics:

- At `95%` electrical/coil efficiency (`5%` waste heat), waste power is **`5.66 × 10²⁰ W` (`566 EW`)**.
- Spread evenly across Mercury's entire `7.48 × 10¹³ m²` surface, that heat flux is **`7.56 MW/m²`**.
- By Stefan–Boltzmann ($T = (F/\sigma)^{1/4}$), Mercury's equilibrium surface temperature climbs to **`3,398 K`**—above silicate rock's `~2,800–3,000 K` boiling point, melting and vaporizing the crust and ruining surface launch tracks.

---

## 3. Canon Solution: Two-Stage Orbital Accelerator & Gravity/Tether Ring

Splitting launch into two stages cleanly solves both surface heating and recoil transfer (`physics/mercury_rock_mars.py`, Section 6):

| Stage | Velocity Range | Power Load | `5%` Waste Heat | Thermal Regime |
| :--- | :---: | :---: | :---: | :--- |
| **Stage 1: Surface → Orbit** | `0 → 4.25 km/s` (`v_esc`) | `2.46 × 10¹⁹ W` (`0.22%` of Forge) | `1.23 × 10¹⁸ W` (`16.4 kW/m²`) | **`733 K`** surface equilibrium (solid, non-melting) |
| **Stage 2: Orbital Accelerator + Radiator Ring** | `4.25 → 108.4 / 74.3 km/s` | `1.13 × 10²² W` (`99.78%` of Forge) | `5.66 × 10²⁰ W` | **`1,500 K`** two-sided radiator ring (`3,000 → 20,000 km`, `16.4×` Mercury area vs. `13.2×` needed) |

### How Gravitational Recoil Coupling ("Gravity Tether") Works
Normally, firing rock from a lightweight orbiting satellite pushes the satellite, not the planet. For a **massive orbiting ring**, gravity itself acts as an unbreakable invisible spring—the exact same physics as NASA's **Gravity Tractor** (and the exact reverse of Mars's Sandbag Ring):

1. Build a heavy ring of mined Mercury rock/metal orbiting at `r ≈ 6,000 km` with mass **`4.06 × 10¹⁸ kg`** (`0.0012%` of Mercury—equivalent to one `130 km` basalt asteroid distributed into a ring).
2. Mount Stage-2 orbital accelerators and radiator wings along that ring.
3. Firing `2.72 billion t/s` of rock backward (`~91.3 km/s` average) pushes the ring off-center from Mercury by ~`10%` (`~600 km`).
4. Because the ring's center of mass sits `600 km` ahead of Mercury, its asymmetric gravitational pull continuously tugs Mercury itself forward with **`100%` of the `2.48 × 10¹⁷ N` recoil thrust**—with zero ropes, zero physical contact, and zero crust stress.
5. *(Mechanical alternative — **Paul Birch Orbital Ring**)*: Hanging electromagnetic tether towers can also physically anchor a low orbital ring to Mercury. Because Mercury rotates very slowly (`58.6` Earth days) and low orbital speed is only `3.0 km/s`, an orbital ring around Mercury is `~2.6×` easier to build than around Earth.

---

## 4. Why Alternative Heat-Disposal Ideas Fail (Hard Numbers)

### A. Covering Mercury in Huge Surface Radiators *(View-Factor Trap)*
In vacuum, heat leaves only as infrared light. Packed vertical fins or radiator forests on Mercury's surface simply radiate infrared light back into each other. By the blackbody enclosure theorem, a planet cannot radiate more than a smooth outer convex sphere wrapping the tips of its tallest radiator towers—and only from its **outward** face (inward radiation reheats Mercury):

| Radiator Temp | Outward Shell Area Needed | Shell Radius | **Required Tower Height** |
| :---: | :---: | :---: | :---: |
| **`1,500 K`** *(red-orange metal)* | `26.3×` Mercury area | `12,521 km` | **`10,081 km`** |
| **`2,000 K`** *(yellow-white)* | `8.3×` Mercury area | `7,043 km` | **`4,603 km`** |
| **`2,500 K`** *(graphite/tungsten)* | `3.4×` Mercury area | `4,508 km` | **`2,068 km`** |
| **`3,000 K`** *(near material limits)* | `1.6×` Mercury area | `3,130 km` | **`690 km`** |

*(Pushing heat uphill from cooler mass-driver coils to `2,500–3,000 K` radiators also requires heat pumps that generate additional waste heat.)* No static structure can stand `2,000–10,000 km` tall under Mercury's `3.7 m/s²` gravity unless dynamically supported in orbit—which turns it straight back into a two-sided orbital radiator ring (`13.2×` area instead of `26.3×`).

### B. Channeling Waste Heat Into Mercury's Core *(Blows the Planet Apart)*
- **Total 500-year `5%` waste heat (`0.05 × 1.79 × 10³² J`):** **`8.95 × 10³⁰ J`**.
- **Energy to vaporize the entire planet Mercury (`~8 MJ/kg`):** **`2.64 × 10³⁰ J`** (waste heat is **`3.4×` larger**).
- **Mercury's total gravitational binding energy ($\frac{3}{5}GM^2/R$):** **`1.79 × 10³⁰ J`** (waste heat is **`5.0×` larger**!).
- Mercury's iron core (`~70%` mass, `~800 J/(kg·K)`) has heat capacity `1.85 × 10²⁶ J/K` (`2.94 × 10²⁶ J/K` for the whole planet):
  - Absorbing all `8.95 × 10³⁰ J` would raise the core by **`+48,431 K`** (`+30,473 K` whole-planet average), turning Mercury into an unbound iron-plasma cloud.
  - Capping core warming at `+1,000 K` absorbs only **`2.06%`** (`1.85 × 10²⁹ J`)—filling up completely in **`10.3 years`** out of 500 (`16.4 years` for the whole planet).
  - Additionally, Mercury's core is already `~1,800–2,000 K`, so heat cannot flow down into it spontaneously from cooler surface hardware (2nd Law of Thermodynamics).

### C. Slowing Down the Firing Cadence *(Steep $T^4$ Penalty)*
Because $T \propto P^{1/4}$, cutting firing rate by `16×` only cuts surface temperature in half:

| Timeline | Forge Power | Flow Rate | `T_surf` (`5%` waste) | `T_surf` (`1%` waste) | `T_surf` (`0.2%` waste) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`500 yr`** *(canon)* | `11.3 ZW` | `2,719 Mt/s` | `3,400 K` | `2,274 K` | `1,521 K` |
| **`2,000 yr`** | `2.84 ZW` | `680 Mt/s` | `2,404 K` | `1,608 K` | `1,075 K` |
| **`10,000 yr`** | `0.57 ZW` | `136 Mt/s` | `1,608 K` | `1,075 K` | `719 K` |
| **`67,000 yr`** | `85 EW` | `20 Mt/s` | `1,000 K` | `669 K` | `447 K` |
| **`278,000 yr`** | `20 EW` | `5 Mt/s` | **`700 K`** | `468 K` | `313 K` |

At `5%` waste heat, keeping Mercury's crust unmelted (`≤ 1,200 K`) stretches the move to **`32,200 years`**; normal dayside temperatures (`≤ 700 K`) take **`278,000 years`**. Even at `99%` efficiency (`1%` waste), keeping `T ≤ 1,000 K` still requires **`13,400 years`**.

### D. Other Rejected Approaches
- **Regenerative rock cooling (dumping waste heat into the fired rock):** At `91.4 km/s`, each kg carries `4,180 MJ/kg` of kinetic energy (`5%` waste = `209 MJ/kg`). Heating rock to `1,500 K` absorbs only `~1.2 MJ/kg` (`0.57%` of waste heat); even full rock vaporization (`~10 MJ/kg`) absorbs only `4.8%`. Requires `99.95%` efficiency to work.
- **Lower exhaust speed (e.g., `30 km/s` instead of `91 km/s`):** Cuts 500-yr power to `3.29 ZW` (`2,495 K` at `5%` waste—still molten), consumes **`34.9%`** of Mercury instead of `13.0%` (losing Venus total eclipses), and no longer reaches Mars head-on.
- **Gravity-assist Shepherd moon (like Titan on Venus):** Zero surface heat on Mercury, but takes many millennia and eliminates Mercury's retrograde rock stream (robbing Mars of `~70%` of its orbital braking).
- **Pure solar-sail / mirror gravity tractor:** Photon pressure ($F = 2P/c$) from `11.3 ZW` produces only `7.5 × 10¹³ N`—**`3,300×` weaker** than firing rock (`2.48 × 10¹⁷ N`), stretching Mercury's move to `~1.6 million years`.
