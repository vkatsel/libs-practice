import kagglehub
import pandas as pd
import numpy as np

# kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
# print(df.tail())

# depression = df[["country", "depression_pct"]]
# print(depression)

# print(europe_depression[["country", "suicide_rate_per100k"]])

mask = (df["region"]=="Europe") & (df["depression_pct"]>5)
europe_depression = df[mask]
# print(europe_depression[["country", "depression_pct"]])

df["millions * rate"] = df["suicide_rate_per100k"] * df["population_millions"] * 10
# print(df[["country", "millions * rate"]])

# rich_mask = (df["gdp_per_2capita_usd"]>=40000) & (df["mh_system_score"]<5)
# rich_df = df[rich_mask]
# rich_df["lack_of_care_mln"] = df["population_millions"] * df["treatment_gap_pct"]
# print(rich_df[["country", "lack_of_care_mln"]])

import matplotlib.pyplot as plt

# days = ['Пн', 'Вв', 'Ср', 'Чт', 'Пт']
# coffee_sales = [45, 50, 42, 60, 85]
#
# plt.figure(figsize=(8, 4)) # figsize=(ширина, висота) в дюймах
# plt.plot(days, coffee_sales, co lor='blue', marker='s', linestyle='--')
# plt.title("Тренд продажів кави")
# plt.xlabel("Дні тижня")
# plt.ylabel("Кількість чашок")
# plt.grid(True) # Вмикаємо сітку
# plt.show() # Відображаємо результат

# top_5 = df.nlargest(5, "depression_pct")
#
# plt.figure(figsize=(8,4))
#
# plt.plot(top_5["country"], top_5["depression_pct"], marker="o", label="depression", linewidth=2)
# plt.plot(top_5["country"], top_5["anxiety_pct"], marker="s", label="anxiety")
# plt.title("Anxiety vs Depression (%)")
# plt.xlabel("Countries")
# plt.ylabel("Percents")
# plt.legend()
# plt.show()

plt.figure(figsize=(8,4))

plt.scatter(df["social_media_hours_daily"], df["youth_mh_crisis_score"], marker="o")
m, b = np.polyfit(df["social_media_hours_daily"], df["youth_mh_crisis_score"], 1)
plt.plot(df["social_media_hours_daily"], m*df["social_media_hours_daily"] + b)
plt.xlabel("hours spent on social media per day")
plt.ylabel("mental health crisis score")
plt.grid(True)
plt.show()
