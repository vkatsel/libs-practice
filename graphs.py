import matplotlib.pyplot as plt
import kagglehub
import pandas as pd
import numpy as np

# kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
# print(df.head())

depression = df[["depression_pct", "country"]]
#print(depression)

# days = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт']
# coffee_sales = [45,50,42,60,85]
#
# plt.figure()
# plt.plot(days, coffee_sales, color='maroon', marker='o', linestyle='--')
# plt.title("Тренд продажів кави")
# plt.xlabel("Дні тижня")
# plt.ylabel("Кількість чашок")
# plt.grid(True, linestyle = '-', color = 'gray', alpha = 0.5)
# plt.show()
#
# drinks = ['Еспресо', 'Лате', 'Капучино']
# drinks_amount = [30, 44, 100]
# colors = ['brown', 'sienna', 'peru']
# plt.figure()
# # plt.ylim(0, max(drinks_amount) + 10)
# plt.bar(drinks, drinks_amount, color = colors)
# plt.show()

plt.figure(figsize=(8,4))
plt.title("Mental Health vs Social Media")
plt.xlabel("Hours spent on social media")
plt.ylabel("Mental crisis score")
plt.grid(True, linestyle='--')
m, b = np.polyfit(df["social_media_hours_daily"], df["youth_mh_crisis_score"], 1)
plt.plot(df["social_media_hours_daily"], m*df["social_media_hours_daily"] + b, color='maroon', label="Regression")
plt.scatter(df["social_media_hours_daily"], df["youth_mh_crisis_score"],
            s=100, color='maroon', alpha=0.5)

plt.show()