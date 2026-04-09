import matplotlib.pyplot as plt
import numpy as np

def extract_series(results, key):
    return [lap[key] for lap in results]

def plot_lap_times(results, label=None):
    laps = extract_series(results, "lap")
    lap_times = extract_series(results, "lap_time")

    plt.figure()
    plt.plot(laps, lap_times, label=label)

    plt.xlabel("Lap")
    plt.ylabel("Lap Time (s)")
    plt.title("Lap Time Evolution")

    if label:
        plt.legend()

    plt.show()

def plot_temperature(results, label=None):
    laps = extract_series(results, "lap")
    temps = extract_series(results, "temperature")

    plt.figure()
    plt.plot(laps, temps, label=label)

    plt.xlabel("Lap")
    plt.ylabel("Tyre Temperature (°C)")
    plt.title("Tyre Temperature Evolution")

    if label:
        plt.legend()

    plt.show()

def plot_degradation(results, label=None):
    laps = extract_series(results, "lap")
    deg = extract_series(results, "degradation_penalty")

    plt.figure()
    plt.plot(laps, deg, label=label)

    plt.xlabel("Lap")
    plt.ylabel("Degradation Penalty (s)")
    plt.title("Tyre Degradation")

    if label:
        plt.legend()

    plt.show()

def plot_multiple_stints(stint_list, labels):
    plt.figure()

    for stint, label in zip(stint_list, labels):
        laps = extract_series(stint, "lap")
        lap_times = extract_series(stint, "lap_time")

        plt.plot(laps, lap_times, label=label)

    plt.xlabel("Lap")
    plt.ylabel("Lap Time (s)")
    plt.title("Stint Comparison")

    plt.legend()
    plt.show()

def plot_uncertainty_band(all_runs): #For Monte Carlo simulations later
    lap_times_matrix = np.array([extract_series(run, "lap_time") for run in all_runs])

    mean = np.mean(lap_times_matrix, axis=0)
    std = np.std(lap_times_matrix, axis=0)

    laps = range(1, len(mean) + 1)

    plt.figure()
    plt.plot(laps, mean)

    plt.fill_between(laps, mean - std, mean + std, alpha = 0.3)

    plt.xlabel("Lap")
    plt.ylabel("Lap Time (s)")
    plt.title("Lap Time Uncertainty Band")

    plt.show()