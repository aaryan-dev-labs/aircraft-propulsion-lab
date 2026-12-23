# 796cc Alto F8-Series PSRU Torque & Climb Rate Estimator

psru_ratio = 2.8
belt_efficiency = 0.96
torque_mult = psru_ratio * belt_efficiency
mtow_n = 210.0 * 9.81

print(f"PSRU Reduction: {psru_ratio}:1 | Belt Efficiency: {belt_efficiency*100:.0f}% | Torque Multiplier: {torque_mult:.2f}x\n")

for rpm, engine_nm, thrust_n in [(4000, 52.0, 290.0), (5000, 61.0, 440.0), (6000, 64.0, 595.0), (7000, 59.0, 740.0)]:
    prop_torque = engine_nm * torque_mult
    excess_thrust = thrust_n - 210.0  # Assuming ~210 N cruise airframe drag
    climb_rate = (excess_thrust * 22.0) / mtow_n
    print(f"Engine: {rpm} RPM | Prop Torque: {prop_torque:.1f} Nm | Static Thrust: {thrust_n:.0f} N | Est. Climb: {climb_rate:.2f} m/s")
