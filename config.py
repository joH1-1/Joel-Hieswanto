TYRE_COMPOUNDS = {
    "soft": {
        "base_time": 90.0,
        "deg_rate": 0.05,
        "optimal_temp": 95,
        "warmup_laps": 3,
        "noise_std": 0.15,

        "cliff_start": 18,
        "cliff_severity": 0.04,

        "initial_temp": 70,
        "equilibrium_temp": 100,
        "heating_rate": 3,
        "optimal_temp": 95,
        "temp_sensitivity": 0.015,
        "drift_rate": 0.1,

        "noise_std": 0.08
    },
    "medium": {
        "base_time": 90.4,
        "deg_rate": 0.03,
        "optimal_temp": 98,
        "warmup_laps": 4,
        "noise_std": 0.12,

        "cliff_start": 22,
        "cliff_severity": 0.03,

        "initial_temp": 68,
        "equilibrium_temp": 102,
        "optimal_temp": 98,
        "heating_rate": 4,
        "temp_sensitivity": 0.012,
        "drift_rate": 0.06,

        "noise_std": 0.06
    },
    "hard": {
        "base_time": 90.6,
        "deg_rate": 0.01,
        "optimal_temp": 101,
        "warmup_laps": 5,
        "noise_std": 0.09,

        "cliff_start": 26,
        "cliff_severity": 0.02,

        "initial_temp": 65,
        "equilibrium_temp": 104,
        "optimal_temp": 100,
        "heating_rate": 5,
        "temp_sensitivity": 0.010,
        "drift_rate": 0.03,

        "noise_std": 0.04

    }
}