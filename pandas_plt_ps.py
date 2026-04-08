import kagglehub
import pandas as pd

#kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
# print(df.head()) #df means dataframe
# depression = df[["depression_pct", "country"]]
# # europe_depression = df[df["region"] == "Europe"]
#
# mask = (df["region"] == "Europe") & (df["depression_pct"] > 5)
# europe_depression = df[mask]
# print(europe_depression[["country", "depression_pct"]])

new_dataframe = df["suicide_rate_per100k"] * df["population_millions"]
print(new_dataframe)
df["millions * rate"] = df["suicide_rate_per100k"] * df["population_millions"] * 10
print(df[["country", "millions * rate"]])