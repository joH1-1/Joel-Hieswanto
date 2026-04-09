import copy
from stint_simulator import simulate_stint
from plotting import plot_multiple_stints, plot_uncertainty_band

def degradation_sensitivity(base_params, deg_rates, num_laps, base_lap_time):
    results = []
    labels = []

    for rate in deg_rates:
        params = copy.deepcopy(base_params)
        params["deg_rate"] = rate

        stint = simulate_stint(num_laps, base_lap_time, params)

        results.append(stint)
        labels.append(f"deg={rate}")

    plot_multiple_stints(results, labels)

def temperature_sensitivity(base_params, optimal_temps, num_laps, base_lap_time):
    results = []
    labels = []

    for temp in optimal_temps:
        params = copy.deepcopy(base_params)
        params["optimal_temp"] = temp

        stint = simulate_stint(num_laps, base_lap_time, params)

        results.append(stint)
        labels.append(f"optT={temp}")

    plot_multiple_stints(results, labels)

def compound_comparison(compound_dict, num_laps, base_lap_time):
    results = []
    labels = []

    for name, params in compound_dict.items():
        stint = simulate_stint(num_laps, base_lap_time, params)
        results.append(stint)
        labels.append(name)

    plot_multiple_stints(results, labels)

def stint_length_study(base_params, lengths, base_lap_time):
    results = []
    labels = []

    for length in lengths:
        stint = simulate_stint(length, base_lap_time, base_params)
        results.append(stint)
        labels.append(f"{length} laps")

    plot_multiple_stints(results, labels)

def monte_carlo_study(params, runs, num_laps, base_lap_time):
    all_runs = []
    for _ in range(runs):
        stint = simulate_stint(num_laps, base_lap_time, params)
        all_runs.append(stint)

    plot_uncertainty_band(all_runs)