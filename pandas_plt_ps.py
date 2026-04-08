import kagglehub
import pandas as pd
import matplotlib.pyplot as plt
# kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
# print(df.head())

# depression = df[['depression_pct','country']]
# print(depression)
# mask=((df["region"] =="Europe") & (df["depression_pct"]>5))
# europe_depression = df[mask]
# print(europe_depression[["country", "depression_pct"]])


# df["millions*rate"] = df["suicide_rate_per100k"] * df["population_millions"]
# print(df[["country","millions*rate"]])
# gdp_geq_40k=df[(df["gdp_per_capita_usd"]>40000) & (df["mh_system_score"]<5)]
# print(gdp_geq_40k)
# gdp_geq_40k_low_help = gdp_geq_40k[(gdp_geq_40k["mh_system_score"]<5)]
# gdp_geq_40k_low_help["lack_of_care_mln"]=gdp_geq_40k_low_help["population_millions"]*gdp_geq_40k_low_help["treatment_gap_pct"]/100
# print(gdp_geq_40k_low_help[["country","mh_system_score","gdp_per_capita_usd","lack_of_care_mln"]])


# top_5=df.nlargest(5,"depression_pct")
# print(top_5)
# plt.plot(top_5["country"],top_5["depression_pct"],marker="o", label="depression", linewidth=2)
#
# plt.plot(top_5["country"],top_5["anxiety_pct"],marker="s", label="anxiety")
# plt.title("Anxiety vs Depression (%)")
# plt.xlabel("Countries")
# plt.ylabel("Percents")
# plt.legend()
# plt.show()

plt.figure(figsize=(6,6))
plt.xlabel("social_media_hours_daily")
plt.ylabel("youth_mh_crisis_score")
plt.scatter(df["social_media_hours_daily"],df["youth_mh_crisis_score"],color="red")
plt.legend()
plt.show()
