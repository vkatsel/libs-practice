import kagglehub
import pandas as pd
import matplotlib.pyplot as plt

#kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
# print(df.head()) #df means dataframe
# depression = df[["depression_pct", "country"]]
# # europe_depression = df[df["region"] == "Europe"]
#
# mask = (df["region"] == "Europe") & (df["depression_pct"] > 5)
# europe_depression = df[mask]
# print(europe_depression[["country", "depression_pct"]])

# new_dataframe = df["suicide_rate_per100k"] * df["population_millions"]
# print(new_dataframe)
# df["millions * rate"] = df["suicide_rate_per100k"] * df["population_millions"] * 10
# print(df[["country", "millions * rate"]])

# mask = (df["gdp_per_capita_usd"] > 1000) & (df["mh_system_score"] < 5)
#
# gdp_and_mh = df[mask][["country",
#                        "gdp_per_capita_usd",
#                        "mh_system_score",
#                        "population_millions",
#                        "treatment_gap_pct"]]
# print(gdp_and_mh)
#
# gdp_and_mh["lack_of_care_mln"] = gdp_and_mh["population_millions"] * (gdp_and_mh["treatment_gap_pct"] / 100)
# print(gdp_and_mh[["country", "lack_of_care_mln"]])

# top_5 = df.nlargest(5, "depression_pct")
# plt.figure(figsize=(8, 4))
# plt.title("Anxiety vs Depression (%)")
# plt.xlabel("Countries")
# plt.ylabel("Percents of people")
# plt.plot(top_5["country"], top_5["depression_pct"],
#          marker = "o", label="depression", linewidth=2)
# plt.plot(top_5["country"], top_5["anxiety_pct"],
#          marker = "s", label="anxiety")
# plt.legend()
# plt.show()

plt.figure(figsize=(8, 4))
plt.title("Mental Health vs Social Media")
plt.xlabel("Hours spent on social media")
plt.ylabel("Mental crisis score")
plt.scatter(df["social_media_hours_daily"],
            df["youth_mh_crisis_score"],
            color="red", s=50, alpha=0.5)
plt.grid(True, linestyle="--")
plt.show()
