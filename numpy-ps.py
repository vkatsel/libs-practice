# Setup
import numpy as np
import pandas as pd
import kagglehub
from numpy.ma.core import append

# Live Coding 1
views = np.array([15000, 32000, 8500, 45000])
likes = np.array([1200, 3000, 800, 4100])
comments = np.array([150, 400, 50, 600])

# TODO:
total_interactions = likes + comments
engagement_rate = (total_interactions / views) * 100
print(f"The engagement rate was: {np.round(engagement_rate)}")


# Guided Practice 1
rpm = np.array([1.5, 2.0, 0.8, 2.5])
production_cost = np.array([10, 30, 5, 50])

# TODO:
clear_revenue = (rpm * views / 1000) - production_cost
print(f"The clear revenue was: {np.round(clear_revenue)}")
print(f"The most profitable video: {np.argwhere(clear_revenue == np.max(clear_revenue))}")


# Live Coding 2
cpu_load = np.array([
    [45, 50, 55, 40, 48],  # Server 1
    [88, 92, 95, 89, 94],  # Server 2
    [20, 25, 22, 18, 30]   # Server 3
])

# TODO:
mean_load = np.mean(cpu_load, axis=1)
max_load = np.max(cpu_load, axis=1)
over_90 = cpu_load[cpu_load > 90]
print(f"The mean load was: {np.round(mean_load)}")
print(f"The maximum load was: {np.round(max_load)}")
print(f"The over_90 percentile was {np.round(over_90)}")
print(f"over 90 percentile was {np.round(over_90)}")
print(f"Number: {over_90.size}")



# Guided Practice 2
pings = np.array([
    [45, 50, 48, 55],       # Server 1
    [120, 115, 210, 130],   # Server 2
    [300, 250, 310, 280],   # Server 3
    [15, 20, 18, 22]        # Server 4
])

# TODO:
min_time = np.min(pings, axis=1)
delay = pings[pings > 200]
mean_delay = np.mean(delay)
percentile = (delay.size / pings.size) * 100
print(f"The minimal delay was {np.round(min_time)}")
print(f"The mean delay was: {np.round(mean_delay)}")
print(f"Number of delays: {delay.size}")
print(f"The percentile was {np.round(percentile)}")




Live Coding 3
kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026",
                                  output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
print(df.head())

# TODO: