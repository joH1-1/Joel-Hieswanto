import numpy as np

def get_random_noise(std_dev=0.05, mean=0.0):
    noise = np.random.normal(mean, std_dev)
    return noise