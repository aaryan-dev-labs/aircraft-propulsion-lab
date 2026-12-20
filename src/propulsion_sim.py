airframe_mass_kg = 42.0
total_weight_n = airframe_mass_kg * 9.81

for rpm in range(2000, 8000, 1000):
    static_thrust_n = 0.000012 * (rpm ** 2)
    tw_ratio = static_thrust_n / total_weight_n
    status = "CLIMB CAPABLE" if tw_ratio >= 0.45 else "INSUFFICIENT THRUST"
    print(f"RPM: {rpm} | Thrust: {static_thrust_n:.1f} N | T/W: {tw_ratio:.2f} | {status}")
