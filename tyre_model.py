import numpy as np

def warmup_penalty(lap, warmup_laps, max_penalty=1.2):
    if lap >= warmup_laps:
        return 0.0
    return max_penalty * np.exp(-lap / warmup_laps)

def degradation_penalty(lap, deg_rate):
    return deg_rate * lap

def tyre_cliff_penalty(lap, cliff_start=18, severity=0.04):
    if lap < cliff_start:
        return 0.0  
    return severity * (lap - cliff_start)**2

def get_total_degradation_penalty(lap, params):
    warmup = warmup_penalty(lap, params["warmup_laps"])
    deg = degradation_penalty(lap, params["deg_rate"])
    cliff = tyre_cliff_penalty(lap,params.get("cliff_start", 100), params.get("cliff_severity", 0.0))
    return warmup + deg + cliff