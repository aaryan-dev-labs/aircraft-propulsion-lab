import math

# 1. Floor Frame Taper & Cross-Diagonal Symmetry Check
nose_width_in = 25.0
rear_width_in = 31.0
skid_length_in = 72.0
avg_width_in = (nose_width_in + rear_width_in) / 2.0
diagonal_in = math.sqrt(skid_length_in**2 + avg_width_in**2)
print(f"Floor Frame Target Diagonal: {diagonal_in:.2f} in ({diagonal_in * 25.4:.0f} mm) | Max Shop Tolerance: +/- 2 mm\n")

# 2. Main Axle Cantilever Bending Stress (1.0 in OD, 1.04 mm wall steel tube)
r_o = 12.70  # mm
r_i = 11.66  # mm
moment_inertia = (math.pi / 4.0) * (r_o**4 - r_i**4)
yield_strength_mpa = 240.0
dynamic_load_n = 1100.0  # 2.2g landing bump factor per wheel

for label, arm_mm in [("Wide Track (60 in)", 381.0), ("Inboard Track (36 in)", 110.0)]:
    bending_moment_nmm = dynamic_load_n * arm_mm
    stress_mpa = (bending_moment_nmm * r_o) / moment_inertia
    fos = yield_strength_mpa / stress_mpa
    status = "SAFE" if fos >= 2.0 else "UNSAFE (NEAR YIELD)"
    print(f"{label}: Arm = {arm_mm:.0f} mm | Stress = {stress_mpa:.1f} MPa | FoS = {fos:.2f} | {status}")

# 3. Longitudinal Center of Gravity (CoG) Moment Balance (Datum = Nose 0 in)
components = [
    ("Stripped F8 Engine (Shifted Aft)", 52.0, 0.0),
    ("Tubular Steel Airframe", 16.05, 42.0),
    ("Pilot + Test Rig", 65.0, 48.0),
]
total_mass = sum(m for _, m, _ in components)
cg_station = sum(m * x for _, m, x in components) / total_mass
print(f"\nTotal Airframe + Pilot Mass: {total_mass:.2f} kg | Computed CoG Station: {cg_station:.2f} in (Target Window: 36.0 - 39.4 in)")
