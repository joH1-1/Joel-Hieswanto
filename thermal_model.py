import numpy as np

def thermal_penalty(temp, params):
    optimal = params["optimal_temp"]
    sensitivity = params["temp_sensitivity"]
    penalty = abs(temp - optimal) * sensitivity
    return penalty

def tyre_temperature(lap, params):
    initial_temp = params["initial_temp"]
    equilibrium_temp = params["equilibrium_temp"]
    heating_rate = params["heating_rate"]
    temp = initial_temp + (equilibrium_temp - initial_temp) * (1 - np.exp(-lap / heating_rate))
    temp += long_run_temp_drift(lap, params.get("drift_rate", 0))
    return temp

def long_run_temp_drift(lap, drift_rate=0.2):
    return drift_rate * lap

def get_thermal_effect(lap, params):
    temp = tyre_temperature(lap, params)
    penalty = thermal_penalty(temp, params)
    return temp, penalty