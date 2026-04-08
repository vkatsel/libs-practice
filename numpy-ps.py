# Setup
import numpy as np
import pandas as pd
import kagglehub

# Live Coding 1
views = np.array([15000, 32000, 8500, 45000])
likes = np.array([1200, 3000, 800, 4100])
comments = np.array([150, 400, 50, 600])

# TODO:
# total_interactions = likes + comments
# engagement_rate = (total_interactions/views)*100
# print(f"the engagement rate was: {np.round(engagement_rate, 0)}")
# # Guided Practice 1
rpm = np.array([1.5, 2.0, 0.8, 2.5])
production_cost = np.array([10, 30, 5, 50])
#
# clear_income = (views/1000)*rpm - production_cost
# a = np.max(clear_income)
# index = np.argwhere(clear_income == a)
# print(f"Список прибутків для кожного відео: {clear_income}\n"
#       f"Номер найприбутковішого відео -> {index} та його прибуток -> {a}$")
# list = clear_income.tolist() #перевести numpy список в звичайний python список
# new_list = []
# for i in range(len(list)):
#     new_list.append(round(list[i], 1))
# print(new_list)
# TODO:



# Live Coding 2
cpu_load = np.array([
    [45, 50, 55, 40, 48],  # Server 1
    [88, 92, 95, 89, 94],  # Server 2
    [20, 25, 22, 18, 30]   # Server 3
])


# TODO:
# mean_load = np.mean(cpu_load, axis=1)
# print(mean_load)
# abs_max_per_serv = np.max(cpu_load, axis=1)
# print(f"The absolute maximum load of one server is {abs_max_per_serv}%")
# critical_loads = cpu_load[cpu_load > 90]
# print(f"Critical loads: {critical_loads}")
# print(f"The number of accidents is: {critical_loads.size}")



# Guided Practice 2
pings = np.array([
    [45, 50, 48, 55],       # Server 1
    [120, 115, 210, 130],   # Server 2
    [300, 250, 310, 280],   # Server 3
    [15, 20, 18, 22]        # Server 4
])

# TODO:
min_per_serv = np.min(pings, axis=1)
abs_mean_delay = np.mean(pings[pings >= 200])
greater_than_200_pings = pings[pings >= 200]
percent = (greater_than_200_pings.size/pings.size)*100
print("Min serv delay", min_per_serv)
print("Abs mean", abs_mean_delay)
print(greater_than_200_pings.size)
print(percent)




# Live Coding 3
# kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026",
#                                   output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
# print(df.head())

# TODO:
df["risk_category"] = np.where(df["treatment_gap_pct"] > 60, "High risk", "Standart")
print(df["risk_category"])