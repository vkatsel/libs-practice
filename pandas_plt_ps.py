import kagglehub
import pandas as pd
import matplotlib.pyplot as plt

# kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
# print(df.head())

# depression = df[['depression_pct', "country"]]
#
#
# europe_depression = df[df["region"] == "Europe"]
# print(europe_depression[["country", "suicide_rate_per100k"]])

# mask = (df["region"] == "Europe") & (df["depression_pct"]>5)
# europe_depression = df[mask]
# print(europe_depression[["country", "depression_pct"]])


# mask = (df["mh_system_score"] > 5) & (df["gdp_per_capita_usd"] >= 40000)
# df["lack_of_care_mln"] = (df["population_millions"]) * (df["treatment_gap_pct"] / 100)
# print(df["lack_of_care_mln"], df[mask])

# top_5 = df.nlargest(5, "depression_pct")
#
# plt.figure(figsize=(8,4))
#
# plt.plot(top_5["country"], top_5["depression_pct"], marker='o', label="depression", linewidth=1)
# plt.plot(top_5["country"], top_5["anxiety_pct"], marker="o", label="anxiety")
# plt.title("Anxiety vs Depression (%)")
# plt.xlabel("Countries")
# plt.ylabel("Persents")
# plt.show()

plt.figure(figsize=(8, 4))
plt.title("Mental Health vs Social Media")
plt.xlabel("Hours spent on social media")
plt.ylabel("Mental crisis score")
plt.scatter(df["social_media_hours_daily"], df["youth_mh_crisis_score"],
            s=100, color="red", alpha=0.5)
plt.grid(True, linestyle="--")
plt.show()

