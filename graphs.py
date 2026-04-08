import matplotlib.pyplot as plt

days = ['Пн', 'Вв', 'Ср', 'Чт', 'Пт']
coffee_sales = [45, 50, 42, 60, 85]

plt.figure(figsize=(8, 4)) # figsize=(ширина, висота) в дюймах
plt.plot(days, coffee_sales, color='blue', marker='o', linestyle='--')
plt.bar(days, coffee_sales, color=["red", "green", "blue", "yellow", "black"])
plt.title('Coffee Sales')
plt.title("Тренд продажів кави")
plt.xlabel("Дні тижня")
plt.ylabel("Кількість чашок")
plt.grid(True) # Вмикаємо сітку
plt.show() # Відображаємо результат