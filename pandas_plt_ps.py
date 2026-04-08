import kagglehub
import pandas as pd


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

gdp_geq_40k = df[df["gdp_per_capita_usd"] >= 40000]
gdp_geq_40k_low_help = gdp_geq_40k[gdp_geq_40k["mh_system_score"] < 5]
gdp_geq_40k_low_help["lack_of_care_mln"] = (gdp_geq_40k_low_help["population_millions"] * gdp_geq_40k_low_help["treatment_gap_pct"] / 100)
# df["lack_of_care_mln"] = df["population_millions"] * (df["treatment_gap_pct"] / 100)
# print(df["lack_of_care_mln"])
