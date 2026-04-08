import kagglehub
import pandas as pd

#kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
#depressed_europe=df[(df["region"]=="Europe") & (df["depression_pct"]>5)]
#print(depressed_europe)
#wealthy_also_cry = df[(df["mh_system_score"]<5)&(df["gdp_per_capita_usd"]>40000)]

#print(wealthy_also_cry)
df["lack_of_care_mln"] = df["population_millions"]*df["treatment_gap_pct"]/100
print(df)

