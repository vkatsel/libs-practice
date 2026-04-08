# import kagglehub
# import pandas as pd
import matplotlib.pyplot as plt


# kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
# print(df.tail())
#
# depression = df[["depression_anxiety_comorbidity_est_pct", "country"]]
# # print(depression)
#
# europe_depression = df[df["region"] == "Europe"]
# print(europe_depression[["country", "suicide_rate_per100k"]])

# europe_depression = df[(df["region"] == "Europe") & (df["depression_pct"] > 5)]
# mask = (df["region"] == "Europe") & (df["depression_pct"] > 5)
# europe_depression = df[mask]
# print(europe_depression)
#
# new_dataframe = df["suicide_rate_per100k"] * df["population_millions"]
# print(new_dataframe)

# df["millions * rate"] = df["suicide_rate_per100k"] * df["population_millions"]
# print(df[["country", "millions * rate"]])

# __guided task___

# gdp_geq_40k = df[df["gdp_per_capita_usd"] >= 40000]
# gdp_geq_40k_low_help = gdp_geq_40k[gdp_geq_40k["mh_system_score"] < 5]
# gdp_geq_40k_low_help["lack_of_care_mln"] = (gdp_geq_40k_low_help["population_millions"] * gdp_geq_40k_low_help["treatment_gap_pct"] / 100)
# # df["lack_of_care_mln"] = df["population_millions"] * (df["treatment_gap_pct"] / 100)
# print(df["lack_of_care_mln"])


#
# days = ['Пн', 'Вв', 'Ср', 'Чт', 'Пт']
# coffee_sales = [45, 50, 42, 60, 85]

# plt.figure(figsize=(8, 4), facecolor="grey", edgecolor='blue', linewidth=2, num="МІША МІША МІША") # figsize=(ширина, висота) в дюймах
# plt.plot(days, coffee_sales, color='red', marker='*', markersize=3, linestyle='-', linewidth=1, alpha=0.1)
# plt.title("Тренд продажів кави")
# plt.xlabel("Дні тижня")
# plt.ylabel("Кількість чашок")
# plt.grid(False) # Вмикаємо сітку
# plt.show() # Відображаємо результат
# plt.legend(label="Точки означають це")

#
# names = ["Coffe", "Late", "Cola"]
# amount = [120, 60, 200]
# plt.figure(figsize=(4, 4))
# plt.pie(amount, labels=names) ##color="green", num="pie"##)
# plt.show()
#
# top_5 = df.nlargest(5, "depression_pct")
# plt.figure(figsize=(8, 4), num="Graphic of")
# plt.plot(top_5["country"], top_5["depression_pct"],
#          marker="o", label="depression", linewidth=2)
# plt.plot(top_5["country"], top_5["anxiety_pct"],
#          marker="s", label="anxiety", linewidth=2)
# plt.title("Anxiety vs Depression (%)")
# plt.grid(True)
# plt.xlabel("Countries")
# plt.ylabel("Percents")
# plt.show()


plt.figure(figsize=(8, 4))
plt.title("Mental Health vs Social Media")
plt.xlabel("Hours spent on social media")
plt.ylabel("Mental crisis score")
plt.scatter(df["social_media_hours_daily"], df["youth_mh_crisis_score"],
            s=100, color="red", alpha=0.5)
plt.grid(True, linestyle="--")
plt.show()