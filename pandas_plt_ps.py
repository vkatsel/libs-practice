import kagglehub
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
# print(df.tail())

# depression = df[["depression_pct", "country"]]


# mask = (df["region"] == "Europe") & (df["depression_pct"]> 5)
# europe_depression = df[mask]
# print(europe_depression[["country", "depression_pct"]])

# df["millions_mult_rate"] = df["suicide_rate_per100k"] * df["population_millions"] * 10
# print(df[["country", "millions_mult_rate"]])

# gdp_geq_40k = df[df["gdp_per_capita_usd"] <= 10000]
# gdp_geq_40k_low_help = gdp_geq_40k[gdp_geq_40k["mh_system_score"] < 5]
# gdp_geq_40k_low_help["lack_of_care_mln"] = (gdp_geq_40k_low_help["population_millions"] *
#                                             gdp_geq_40k_low_help["treatment_gap_pct"] / 100)
#
# print(gdp_geq_40k_low_help[["country", "mh_system_score", "gdp_per_capita_usd", "lack_of_care_mln"]])

# top_5 = df.nlargest(5, "depression_pct")
#
# plt.figure(figsize=(8, 4))
#
# plt.plot(top_5["country"], top_5["depression_pct"],
#          marker="o", label="depression", linewidth=2)
# plt.plot(top_5["country"], top_5["anxiety_pct"],
#          marker="s", label="anxiety")
# plt.title("Anxiety vs Depression (%)")
# plt.xlabel("Countries")
# plt.ylabel("Percents")
# plt.legend()
# plt.show()

plt.figure(figsize=(8, 4))
plt.title("Mental Health vs Social Media")
plt.xlabel("Hours spent on social media")
plt.ylabel("Mental crisis score")
plt.scatter(df["social_media_hours_daily"], df["youth_mh_crisis_score"],
            s=100, color="red", alpha=0.5)

m, b = np.polyfit(df["social_media_hours_daily"], df["youth_mh_crisis_score"], 1)
plt.plot(df["social_media_hours_daily"], m*df["social_media_hours_daily"] + b, color='red', label='Regression Line')

plt.grid(True, linestyle="--")
plt.show()


