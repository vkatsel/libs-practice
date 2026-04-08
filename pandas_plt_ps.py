# import kagglehub
# import pandas as pd
# import matplotlib.pyplot as plt
# import numpy as np
# #
# kagglehub.dataset_download("alitaqishah/global-mental-health-crisis-index-2026", output_dir="datasets", force_download=True)
# df = pd.read_csv("datasets/Global_Mental_Health_Crisis_Index_2026.csv")
# depression = df[["country", "depression_pct"]]
# #
# # # mask = (df["region"] == "Europe") & (df["depression_pct"] > 5)
# # # europe_depression = df[mask]
# # # print(europe_depression[["country", "suicide_rate_per100k"]])
# # # print(europe_depression[["country", "depression_pct"]])
# #
# # # df["millions_mult_rate"] = df["suicide_rate_per100k"] * df["population_millions"] * 10
# # # print(df[["country", "millions_mult_rate"]])
# #
# #
# # gdp_geq_40k = df[(df["gdp_per_capita_usd"] <= 10000) & (df["mh_system_score"] < 5)]
# # gdp_geq_40k["lack_of_care_mln"] = (gdp_geq_40k["population_millions"] * gdp_geq_40k["treatment_gap_pct"] / 100)
# # print(gdp_geq_40k[["country", "mh_system_score", "gdp_per_capita_usd", "lack_of_care_mln"]])
#
# # days = ['Пн', 'Вв', 'Ср', 'Чт', 'Пт']
# # coffee_sales = [45, 50, 42, 60, 85]
# #
# # plt.figure(figsize=(8, 4)) # figsize=(ширина, висота) в дюймах
# # plt.plot(days, coffee_sales, color='blue', marker='o', linestyle='--')
# # plt.title("Тренд продажів кави")
# # plt.xlabel("Дні тижня")
# # plt.ylabel("Кількість чашок")
# # plt.grid(True) # Вмикаємо сітку
# # plt.show() # Відображаємо результат
# #
# # drinks = ['Еспресо', 'Латте', 'Капучино']
# # popularity = [120, 300, 250]
# #
# # plt.figure(figsize=(8, 4))
# # plt.bar(drinks, popularity, color=['#8B4513', '#DEB887', '#D2B48C'])
# # plt.title("Популярність напоїв")
# # plt.ylabel("Кількість замовлень")
# # plt.show()
#
# # top_5 = df.nlargest(5, 'depression_pct')
# # plt.figure(figsize=(8,4))
# #
# # plt.plot(top_5["country"], top_5["depression_pct"], marker='o', label = "depression")
# # plt.plot(top_5["country"], top_5["anxiety_pct"], marker = "s", label = "anxiety")
# # plt.xlabel("Countries")
# # plt.ylabel("Percents")
# # plt.legend()
# # plt.show()
#
#
# plt.figure(figsize=(8,4))
# plt.scatter(df["social_media_hours_daily"], df["youth_mh_crisis_score"], color="blue", marker="o")
# plt.xlabel("Hours spent on social media")
# plt.ylabel("Mental health crisis score")
# coef = np.polyfit(df["social_media_hours_daily"],df["youth_mh_crisis_score"],5)
# poly1d_fn = np.poly1d(coef)
# # poly1d_fn is now a function which takes in x and returns an estimate for y
#
# plt.plot(df["social_media_hours_daily"],df["youth_mh_crisis_score"], 'yo', df["social_media_hours_daily"], poly1d_fn(df["social_media_hours_daily"]))
# plt.grid(True)
# plt.show()