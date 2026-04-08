import kagglehub
import pandas as pd
import matplotlib.pyplot as plt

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

top_5 = df.nlargest(100, "depression_pct")
top_5 = top_5[["country", "depression_pct", "anxiety_pct"]]
print(top_5)

plt.figure(figsize = (9, 7))

plt.plot(top_5["country"], top_5["depression_pct"], label="depression")
plt.plot(top_5["country"], top_5["anxiety_pct"], label="anxiety")
plt.grid(True)
plt.xlabel("Countries")
plt.ylabel("Percents")
plt.legend()
plt.title("Anxiety vs Depression Pct")
plt.show()


