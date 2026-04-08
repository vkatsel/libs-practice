# Setup
import numpy as np
import pandas as pd
import kagglehub
#
# # Live Coding 1
# views = np.array([15000, 32000, 8500, 45000])
# likes = np.array([1200, 3000, 800, 4100])
# comments = np.array([150, 400, 50, 600])
#
# # TODO:
# total_interactions = likes + comments
# print(total_interactions)
# engagement_rate = total_interactions / views * 100
# print(f"the engagement rate is {np.round(engagement_rate)}.")
#
# # Guided Practice 1
# rpm = np.array([1.5, 2.0, 0.8, 2.5])
# production_cost = np.array([10, 30, 5, 50])
#
# # TODO:
# revenue = views / 1000 * rpm - production_cost
# print(revenue.tolist())
# print(f"{revenue.max()}, {np.argwhere(revenue == np.max(revenue))[0][0]}")


# Live Coding 2
cpu_load = np.array([
    [45, 50, 55, 40, 48],  # Server 1
    [88, 92, 95, 89, 94],  # Server 2
    [20, 25, 22, 18, 30]   # Server 3
])

# TODO:
avg_load = cpu_load.mean(axis=1)
min_load = cpu_load.min(axis=1)
max_load = cpu_load.max(axis=1)
absolute_max_load = cpu_load.max()
critical_loads = cpu_load[cpu_load > 90]

print("mean load", avg_load)
print("total max load", absolute_max_load)
print("critical loads", critical_loads.size)
print("min load", min_load)
print("max load", max_load)



# Guided Practice 2
pings = np.array([
    [45, 50, 48, 55],       # Server 1
    [120, 115, 210, 130],   # Server 2
    [300, 250, 310, 280],   # Server 3
    [15, 20, 18, 22]        # Server 4
])

# TODO:
min_ping = pings.min(axis=1)
max_ping = pings.max(axis=1)
print("min ping", min_ping)
print("max ping", max_ping)
mean_ping_g200 = pings[pings > 200].mean()
print("mean ping > 200 - ", mean_ping_g200, ". Their count - ", pings[pings > 200].size)
ping_g200_percent = pings[pings > 200].size / pings.size * 100
print(ping_g200_percent, "% slow servers")





# Live Coding 3
#kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026",
#                                  output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
# print(df.head())

# TODO:
df["risk_category"] = np.where(df["treatment_gap_pct"] > 60, "High risk", 'Standard')
print(df)