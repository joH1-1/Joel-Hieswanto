from stint_simulator import simulate_stint
from config import TYRE_COMPOUNDS
from plotting import plot_lap_times, plot_temperature, plot_degradation, plot_multiple_stints
from analysis import degradation_sensitivity, temperature_sensitivity, compound_comparison, stint_length_study

def main():
    base_lap_time = 90.0 #Base settings
    num_laps = 20

    tyre = TYRE_COMPOUNDS["medium"] #Loading the tyre compound

    results = simulate_stint(num_laps=num_laps, base_lap_time=base_lap_time, params=tyre) #Single stint simulation

    plot_lap_times(results, label="Medium") #Basic plots
    plot_temperature(results, label="Medium")
    plot_degradation(results, label="Medium")

    medium_stint = simulate_stint(20, base_lap_time, TYRE_COMPOUNDS["medium"]) #Multiple Simulation Example
    hard_stint = simulate_stint(20, base_lap_time, TYRE_COMPOUNDS["medium"])

    plot_multiple_stints([medium_stint, hard_stint], ["Medium", "Hard"])

    degradation_sensitivity(TYRE_COMPOUNDS["medium"], [0.0015, 0.002, 0.003], 25, base_lap_time) #Engineering Analysis
    temperature_sensitivity(TYRE_COMPOUNDS["medium"], [90, 95, 100], 25, base_lap_time)
    compound_comparison(
        {"Soft": TYRE_COMPOUNDS["soft"], "Medium": TYRE_COMPOUNDS["medium"], "Hard": TYRE_COMPOUNDS["hard"]},
        25,
        base_lap_time
    )

    stint_length_study(TYRE_COMPOUNDS["medium"], [10, 15, 20, 25], base_lap_time)

if __name__ == "__main__":
    main()