import math

# 1. Floor Frame Taper & Cross-Diagonal Symmetry Check
nose_width_in, rear_width_in, skid_length_in = 25.0, 31.0, 72.0
diagonal_in = math.sqrt(skid_length_in**2 + ((nose_width_in + rear_width_in) / 2.0)**2)
print(f"Floor Frame Diagonal: {diagonal_in:.2f} in ({diagonal_in * 25.4:.0f} mm) | Shop Tolerance: +/- 2 mm\n")

# 2. Main Axle Cantilever Bending Stress (1.0 in OD, 1.04 mm wall tube, Z = 540 mm^3, Load = 355 N)
section_modulus = 540.0
yield_strength = 240.0
load_n = 355.0

for label, arm_mm in [("Wide Track (60 in)", 445.0), ("Inboard Track (36 in)", 130.0)]:
    stress = (load_n * arm_mm) / section_modulus
    fos = yield_strength / stress
    status = "SAFE (FoS >= 2.0)" if fos >= 2.0 else "UNSAFE (NEAR YIELD)"
    print(f"{label}: Arm = {arm_mm:.0f} mm | Stress = {stress:.1f} MPa | FoS = {fos:.2f} | {status}")

# 3. Longitudinal Center of Gravity (CoG) Balance (Datum = Nose 0 in)
components = [("Stripped F8 Engine (Shifted Aft)", 52.0, 21.0), ("Tubular Airframe", 16.05, 42.0), ("Pilot + Rig", 65.0, 48.0)]
total_mass = sum(m for _, m, _ in components)
cg_station = sum(m * x for _, m, x in components) / total_mass
print(f"\nTotal Mass: {total_mass:.2f} kg | Computed CoG Station: {cg_station:.2f} in (Target Window: 36.0 - 39.4 in)")
