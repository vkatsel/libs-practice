import kagglehub
import pandas as pd

#kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
#print(df.head())
#print(df.tail())

# depression = df[['depression_pct', "country"]]
# print(depression.head())
# print(depression.tail())
#
# europe_depression = df[df["region"] == "Europe"]
# print(europe_depression[["country", "suicide_rate_per100k"]])

# mask = (df["region"] == "Europe") & (df["depression_pct"] > 5) #змінна для відокремлення умови фільтрації
# europe_depression = df[mask] #використання змінної як фільтра
# print(europe_depression[["country", "depression_pct"]])

# new_df = df["suicide_rate_per100k"] * df["population_millions"]
# print(new_df)

# df["millions_mult_rate"] = df["suicide_rate_per100k"] * df["population_millions"] * 10 #створення колонки
# print(df[["country", "millions_mult_rate"]])


mask_1 = (df["gdp_per_capita_usd"] <= 10000) & (df["mh_system_score"] < 5)
rc = df[mask_1]
rc["lack_of_care_mln"] = ((rc["population_millions"]) * (rc["treatment_gap_pct"]) / 100)
if len(rc) != 0:
    print(rc[["country", "mh_system_score", "gdp_per_capita_usd", "lack_of_care_mln"]])
else:
    print("do not exist")
df["lack_of_care_mln"] = ((df["population_millions"]) * (df["treatment_gap_pct"]) / 100)
print(df[["country", "lack_of_care_mln"]])
