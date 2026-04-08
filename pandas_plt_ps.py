import kagglehub
import pandas as pd

#kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
#print(df.head())

depression = df[["depression_pct", "country"]]
#print(depression)

# europe_depression = df[df["region"] == "Europe"]
# print(europe_depression[["country", "depression_pct"]])
# europe_depression_geq_5 = europe_depression[europe_depression["depression_pct"] >= 5]
# print(europe_depression_geq_5[["country", "depression_pct"]])




