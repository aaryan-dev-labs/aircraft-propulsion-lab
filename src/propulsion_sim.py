import math

# 796cc Suzuki Alto F8-Series Powertrain & Airframe & Wing Aerodynamics (Canonical Specs)
mtow_kg = 210.0
weight_n = mtow_kg * 9.81
wing_area_m2 = 8.92       # 24 ft span x 4.0 ft chord (96 sq ft)
rho = 1.225               # Air density (kg/m^3)
cl_max = 1.35             # Cambered airfoil max lift coefficient

v_stall = math.sqrt((2 * weight_n) / (rho * wing_area_m2 * cl_max))
print(f"Wing Loading: {weight_n / wing_area_m2:.1f} N/m^2 | Stall Speed: {v_stall:.1f} m/s ({v_stall * 3.6:.1f} km/h)\n")

# 2. Propeller Tip Mach & 2.8:1 Belt PSRU Sweep (1.35 m Prop Diameter)
prop_radius_m = 0.675
speed_of_sound = 343.0
psru_ratio = 2.8

for engine_rpm in range(3000, 8000, 1000):
    direct_omega = (2 * math.pi * engine_rpm) / 60.0
    direct_mach = (direct_omega * prop_radius_m) / speed_of_sound

    prop_rpm = engine_rpm / psru_ratio
    psru_omega = (2 * math.pi * prop_rpm) / 60.0
    psru_mach = (psru_omega * prop_radius_m) / speed_of_sound

    status = "OPTIMAL SUBSONIC" if psru_mach < 0.65 else "HIGH TIP DRAG"
    print(f"Engine: {engine_rpm} RPM | Direct Mach: {direct_mach:.2f} -> PSRU (2.8:1) Prop: {prop_rpm:.0f} RPM (Mach {psru_mach:.2f}) | {status}")
