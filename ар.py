import matplotlib.pyplot as plt
import kagglehub
import pandas as pd

# days = ['Пн', 'Вв', 'Ср', 'Чт', 'Пт']
# coffee_sales = [45, 50, 42, 60, 85]
#
# plt.figure(figsize=(8, 4)) # figsize=(ширина, висота) в дюймах
# plt.plot(days, coffee_sales, color='blue', marker='o', linestyle='--')
# plt.title("Тренд продажів кави")
# plt.xlabel("Дні тижня")
# plt.ylabel("Кількість чашок")
# plt.grid(True) # Вмикаємо сітку
# plt.show() # Відображаємо результат
#
# drinks = ['Еспресо', 'Латте', 'Капучино']
# popularity = [120, 300, 250]
#
# plt.figure(figsize=(8, 4))
# plt.bar(drinks, popularity, color=['#8B4513', '#DEB887', '#D2B48C'])
# plt.title("Популярність напоїв")
# plt.ylabel("Кількість замовлень")
# plt.show()

top_5 = df.nlargest(5, 'depression_pct')
plt.figure(figsize=(8,4))

plt.plot