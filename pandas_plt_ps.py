import kagglehub
import pandas as pd
import matplotlib.pyplot as plt

#kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
#depressed_europe=df[(df["region"]=="Europe") & (df["depression_pct"]>5)]
#print(depressed_europe)
#wealthy_also_cry = df[(df["mh_system_score"]<5)&(df["gdp_per_capita_usd"]>40000)]

#print(wealthy_also_cry)
#df["lack_of_care_mln"] = df["population_millions"]*df["treatment_gap_pct"]/100
#print(df)
#top_5=df.nlargest(8,"depression_pct")
#print(top_5)
plt.figure(figsize = (8, 4))
#plt.plot(top_5["country"], top_5["depression_pct"], marker='o', label = "depression", linewidth =2)
#plt.plot(top_5["country"], top_5["anxiety_pct"], marker='s', label="anxiety")
#plt.title("Anxiety vs Depression (%)")
#plt.xlabel("Countries")
#plt.ylabel("%")
#plt.legend()
#plt.show()

plt.scatter(df["social_media_hours_daily"], df["youth_mh_crisis_score"], marker="x")
plt.title("Use of social media vs Mental state")
plt.xlabel("Use of social media")
plt.ylabel("Mental state")
plt.show()