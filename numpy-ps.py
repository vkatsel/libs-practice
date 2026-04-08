# Setup
import numpy as np
import pandas as pd
import kagglehub

# Live Coding 1
# views = np.array([15000, 32000, 8500, 45000])
# likes = np.array([1200, 3000, 800, 4100])
# comments = np.array([150, 400, 50, 600])

# TODO:
# total_interactions = likes + comments
# engagement_rate = (total_interactions / views) * 100
# print(f"the engagement rate is {np.round(engagement_rate)}")
# index = np.argwhere(engagement_rate == 9)
# print(index)

# Guided Practice 1
# views = np.array([15000, 32000, 8500, 45000])
# rpm = np.array([1.5, 2.0, 0.8, 2.5])
# production_cost = np.array([10, 30, 5, 50])
#
# # TODO:
# tot = (views * rpm) / 1000 - production_cost
# m = tot.max()
# print(np.round(tot, 2))
# index = np.argwhere(tot == m)
# print(index)
#
# tot = (views * rpm) / 1000 - production_cost
# list_tot = tot.tolist()
# m = max(list_tot)
# print(f"income: {tot}, the most profitable video: [{list_tot.index(m)}] with profit - {m}")

# Live Coding 2
cpu_load = np.array([
    [45, 50, 55, 40, 48],  # Server 1
    [88, 92, 95, 89, 94],  # Server 2
    [20, 25, 22, 18, 30]   # Server 3
])

# TODO:
# mean_load = np.mean(cpu_load, axis=1)
# print(f"Mean load: {mean_load}")
# max_load_overall = cpu_load.max()
# print(f"Absolute max load: {max_load_overall}")
# mask = cpu_load > 90
# load_over_90 = cpu_load[mask]
# print(f"Critical Loads: {load_over_90}")
# critical_loads = load_over_90.tolist()
# c_i = len(critical_loads) # / critical_loads.size
# print(f"Critical loads count: {c_i}")




# Guided Practice 2
pings = np.array([
    [45, 50, 48, 55],       # Server 1
    [120, 115, 210, 130],   # Server 2
    [300, 250, 310, 280],   # Server 3
    [15, 20, 18, 22]        # Server 4
])

# TODO:
mean_ping = np.mean(pings, axis=1)
print(f"Mean ping: {mean_ping}")
min_ping = pings.min(axis=1)
print(f"Minimal ping: {min_ping}")
ping_more200ms = pings[pings > 200]
print(f"Critical ping: {ping_more200ms}")
print(ping_more200ms.size)
per = (ping_more200ms.size/pings.size) * 100
print(f"Percentage of pings: {per}")




# Live Coding 3
#kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026",
       #                           output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
#print(df.head())

# TODO:
df["risk_category"] = np.where(df["treatment_gap_pct"] > 60, "High risk", "Standard")
print(df)