import kagglehub
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

#kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
#print(df.head())

depression = df[["depression_pct", "country"]]
#print(depression)

# europe_depression = df[df["region"] == "Europe"]
# print(europe_depression[["country", "depression_pct"]])
# europe_depression_geq_5 = europe_depression[europe_depression["depression_pct"] >= 5]
# print(europe_depression_geq_5[["country", "depression_pct"]])

# #нова колонка
# df["suicide_losses_mil"] = df["suicide_rate_per100k"] * 10 * df["population_millions"]
# print(df[["country", "suicide_losses_mil"]])

# gdp_geq_40k = df[df["gdp_per_capita_usd"] >= 1000]
# gdp_geq_40k_low_help = gdp_geq_40k[gdp_geq_40k["mh_system_score"] < 5]
# gdp_geq_40k_low_help["lack_of_care_help_mil"] = (gdp_geq_40k_low_help["population_millions"] *
#                                              gdp_geq_40k_low_help["treatment_gap_pct"] / 100)
# print(gdp_geq_40k_low_help[["country", "lack_of_care_help_mil", "gdp_per_capita_usd"]])

top_5 = df.nlargest(5000, "depression_pct")
top_5 = top_5[["country", "depression_pct", "social_media_hours_daily"]]
#print(top_5)

plt.figure(figsize = (9, 7))

#plt.plot(top_5["country"], top_5["depression_pct"], label="depression")
plt.scatter(top_5["social_media_hours_daily"], top_5["depression_pct"], label="social_media_hours_daily", s=20, color="red", alpha=0.8)
n, b = np.polyfit(top_5["social_media_hours_daily"], top_5["depression_pct"], 1)
plt.plot(top_5["social_media_hours_daily"],n * top_5["social_media_hours_daily"] + b, label='prediction')
plt.grid(True)
plt.xlabel("Screen Time")
plt.ylabel("Depressions")
plt.legend()
plt.title("Screen Time vs Depression Pct")
plt.show()


