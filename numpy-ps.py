# Setup
import numpy as np
import pandas as pd
import kagglehub

# Live Coding 1
views = np.array([15000, 32000, 8500, 45000])
likes = np.array([1200, 3000, 800, 4100])
comments = np.array([150, 400, 50, 600])

# TODO:

total_interactions = likes + comments
engagement_rate = (total_interactions / views) * 100
print(f"THe engagement rate was: {np.round(engagement_rate), 1}")

# Guided Practice 1
rpm = np.array([1.5, 2.0, 0.8, 2.5])
production_cost = np.array([10, 30, 5, 50])

# TODO:

views = np.array([15000, 32000, 8500, 45000])
revenue = rpm*views/1000 - production_cost
print(f"clean profit for each video is {np.round(revenue, 2)}")
print(f"the most profitable video: {np.argwhere(revenue == np.max(revenue))}")


# Live Coding 2
cpu_load = np.array([
    [45, 50, 55, 40, 48],  # Server 1
    [88, 92, 95, 89, 94],  # Server 2
    [20, 25, 22, 18, 30]   # Server 3
])

# TODO:

mean_load = np.mean(cpu_load, axis=1)
print(mean_load)
absolute_max = np.max(cpu_load, axis=1)
print("Absolute max", absolute_max)
critical_load =cpu_load[cpu_load > 90]
print("Critical load", critical_load)
print("Number of accidents", critical_load.size)


# Guided Practice 2
pings = np.array([
    [45, 50, 48, 55],       # Server 1
    [120, 115, 210, 130],   # Server 2
    [300, 250, 310, 280],   # Server 3
    [15, 20, 18, 22]        # Server 4
])

# TODO:

minimal_load =  np.min(pings, axis=1)
average_ping = np.mean(pings)
overdrive_times = pings[pings > 200].size
problem_percentage = pings[pings > 200].size/pings.size * 100
print("Мінімальна затримка: ", minimal_load)
print("Середнє навантаження: ", average_ping)
print("Кілкість випадків, коли час перевищував 200 мс: ", overdrive_times)
print("Відсоток проблемних випадків: ", problem_percentage)




# # Live Coding 3
# kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026",
#                                   output_dir="datasets", force_download=True)
# df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
# # print(df.head())
#
# # TODO: