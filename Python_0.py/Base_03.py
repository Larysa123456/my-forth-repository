# # print(1234 + 5689)
# # print(1000 - 1)
# # print(12 * 12)

# students = 29
# team_size = 4
# print("Кількість команд:", students // team_size)
# print("Без команди:", students % team_size)

# number = 98765
# print(number % 10)
# print(number // 10)

# print(3 ** 4)
# print(144 ** 0.5)

# total = 500
# print(total // 60, "хв", total % 60, "с")

# total = 100
# print(total // 7, "тижнів", total % 7,"днів")

# print((2 + 3) * 4 - 1)

# print((10 + 11 + 9) / 3)

# print(10 - 2 * 3 + 1)
# print(2 ** 2 * 3)

# print(3 * 25 + 2 * 15 + 3)
# a = 7
# b = 4
# print(2 * (a + b))

# print((1 + 2 + 3 + 4) ** 2)
# print(1 + 2 + 3 + 4 ** 2)

# score = 0
# score += 100
# score += 50
# score -= 30
# print(score)

# price = 400
# price *= 2
# price -= 150
# print(price)

# level = 1
# lives = 3
# coins = 10
# level += 1
# lives -= 1
# coins *= 3
# print(level, lives, coins)

# x = 10
# x += 5
# x //= 4
# x **= 2
# print(x)

# savings = 0
# savings += 20 * 6
# savings -= 50
# print(savings)

# m = 7
# m += 3
# print(m)
# m *= 4
# print(m)
# m //= 5
# print(m)
# m %= 5
# print(m)

# import math

# a = 4
# b = 3
# print(math.sqrt(a ** 2 + b ** 2))

# print(0.7 + 0.1)
# print(round(0.7 + 0.1, 2))

# price = 19.9
# print(price * 3)
# print(round(price * 3, 2))

# total = 4550 * 2 + 1225
# print(total // 100, "грн", total % 100, "коп.")

# print(2.5e3)
# print(5e-2)

# print(1 / 3 * 3)
# print(0.1 * 3)

# price = 2400
# discount = 25
# print("Ціна зі знижкою:", price - price * discount / 100)

# day_1 = 12
# day_2 = 15
# day_3 = 9
# print((day_1 + day_2 + day_3) / 3)

# fahrenheit = 98.6
# celsius = (fahrenheit - 32) * 5 / 9
# print(round(celsius, 1))

# length = float(input("Довжина: "))
# width = float(input("Ширина: "))
# print("Площа:", length * width)
# print("Периметр:", 2 * (length + width))

# minutes = int(input("Тривалість, хв: "))
# print(minutes // 60, "год", minutes % 60, "хв")

# VAT = 20
# price_with_vat = 1200
# price = price_with_vat / (1 + VAT / 100)
# print("Без ПДВ:", price)
# print("ПДВ:", price_with_vat - price)

# TIP_PERCENT = 10
# bill = float(input("Сума чеку: "))
# tip = bill * TIP_PERCENT / 100
# print("Чайові:", tip)
# print("Разом:", bill + tip)

# minutes = int(input("Хвилин: "))
# print(minutes // 60, "год", minutes % 60, "хв")

# kmh = int(input("Швидкість, км/год: "))
# print("У м/с:", kmh * 1000 / 3600)

# import math

# cans = 125
# per_box = 12
# print("Коробок:", math.ceil(cans / per_box))

# g1 = int(input("Оцінка 1: "))
# g2 = int(input("Оцінка 2: "))
# g3 = int(input("Оцінка 3: "))
# print("Середнє:", round((g1 + g2 + g3) / 3, 1))

# import random
# random.seed(5)
# a = random.randint(1, 6)
# b = random.randint(1, 6)
# print("Кубики:", a, b)
# print("Сума:", a + b)
# print("Більше:", max(a, b))

# import math
# price = 15999
# months = 6
# monthly = math.ceil(price / months)
# print("Щомісяця:", monthly, "грн")
# print("Переплата:", monthly * months - price, "грн")

# amount = 1870
# print("500:", amount // 500)
# amount %= 500
# print("200:", amount // 200)
# amount %= 200
# print("100:", amount // 100)
# amount %= 100
# print("50:", amount // 50)
# amount %= 50
# print("20:", amount // 20)

# n = int(input("Тризначне число: "))
# hundreds = n // 100
# tens = n // 10 % 10
# units = n % 10
# print("Сума цифр:", hundreds + tens + units)

weight = float(input("Вага, кг: "))
height = float(input("Зріст, м: "))
bmi = weight / height ** 2
print("ІМТ:", round(bmi, 1))