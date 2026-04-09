import numpy as np
from stochastic import get_random_noise
from tyre_model import get_total_degradation_penalty
from thermal_model import tyre_temperature, thermal_penalty

def simulate_stint(num_laps, base_lap_time, params):
    results = []
    temperature = params.get("initial_temp", 90)

    for lap in range(1, num_laps + 1):
        temperature = tyre_temperature(lap, params)

        thermal_pen = thermal_penalty(temperature, params)
        degradation_penalty = get_total_degradation_penalty(lap, params)

        total_penalty = thermal_pen + degradation_penalty

        noise = get_random_noise(std_dev=params.get("noise_std", 0.05))

        lap_time = base_lap_time + total_penalty + noise

        results.append({
            "lap": lap,
            "lap_time": lap_time,
            "temperature": temperature,
            "degradation_penalty": degradation_penalty,
            "thermal_penalty": thermal_pen,
            "total_penalty": total_penalty
        })
    return results