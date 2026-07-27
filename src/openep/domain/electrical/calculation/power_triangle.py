triangle = PowerTriangle(
    active_power=Power(10000),
    power_factor=PowerFactor(0.9),
)

triangle.apparent_power
triangle.reactive_power
triangle.phase_angle