# print(15 > 7)
# print(3 == 3.0)
# print("a" != "a")

# temperature = -3
# is_frozen = temperature < 0
# print(is_frozen)

# print("Python" == "python")
# print("Python".lower() == "python")

# age = int(input("Вік: "))
# print("Повнолітній:", age >= 18)

# print("25" < "100")
# print(int("25") < int("100"))

# balance = 50
# if balance < 100:
#     print("Поповни рахунок")

# number = int(input("Число: "))
# if number < 0:
#     print("Від'ємне число")
# print("Кінець")

# password = "12345"
# if len(password) < 8:
#     print("Пароль закороткий")

# total = int(input("Сума покупки: "))
# if total > 500:
#     print("Безкоштовна доставка!")
# print(f"Сума: {total} грн")

# speed = 72
# if speed > 60:
#     print("Перевищення швидкості!")

# word = input("Слово: ")
# if word[0] == word[0].upper():
#     print("Схоже на ім'я")

#     number = int(input("Число: "))
# if number > 0:
#     print("Додатне")
# else:
#     print("Нуль або від'ємне")

#     number = int(input("Число: "))
# if number > 0:
#     print("Додатне")
# else:
#     print("Нуль або від'ємне")

# hour = 14
# if hour < 12:
#     print("Доброго ранку")
# elif hour < 18:
#     print("Доброго дня")
# else:
#     print("Доброго вечора")

# t = float(input("Температура: "))
# if t <= 0:
#     print("Лід")
# elif t < 100:
#     print("Рідина")
# else:
#     print("Пара")

# total = float(input("Сума: "))
# if total >= 1000:
#     total = total * 0.9
# elif total >= 500:
#     total = total * 0.95
# print(f"До сплати: {total:.2f} грн")

# score = 85
# if score >= 90:
#     print("відмінно")
# elif score >= 75:
#     print("добре")
# elif score >= 60:
#     print("задовільно")

# month = int(input("Місяць: "))
# if month < 1:
#     print("Такого місяця немає")
# elif month <= 2:
#     print("Зима")
# elif month <= 5:
#     print("Весна")
# elif month <= 8:
#     print("Літо")
# elif month <= 11:
#     print("Осінь")
# elif month == 12:
#     print("Зима")
# else:
#     print("Такого місяця немає")

# month = int(input("Місяць: "))
# if month <= 2:
#     print("Зима")
# elif month <= 5:
#     print("Весна")
# elif month <= 8:
#     print("Літо")
# elif month <= 11:
#     print("Осінь")
# elif month == 12:
#     print("Зима")
# else:
#     print("Такого місяця немає")

# temp = 24
# is_sunny = True
# if temp > 20 and is_sunny:
#     print("Йдемо на пляж!")
# else:
#     print("Залишаємось удома")

# age = int(input("Вік: "))
# if age < 7 or age >= 65:
#     print("Безкоштовно")
# else:
# #     print("15 грн")

# n = int(input("Число: "))
# if 1 <= n <= 100:
#     print("У діапазоні")
# else:
#     print("Поза діапазоном")

# print(not True)
# print(not (5 > 3))
# print(not "".isdigit())

# login = input("Логін: ")
# password = input("Пароль: ")
# if login == "admin" and password == "1234":
#     print("Вітаю, адміністраторе!")
# else:
#     print("Доступ заборонено")

# age = int(input("Вік: "))
# with_adult = input("Є дорослий поруч? ") == "так"
# if age >= 16 or with_adult:
#     print("Можна")
# else:
#     print("Не можна")

# is_weekend = True
# weather = "дощ"
# if is_weekend:
#     if weather == "сонце":
#         print("Парк")
#     else:
#         print("Кіно")
# else:
#     print("Робота")

# login = input("Логін: ")
# if login == "olia":
#     password = input("Пароль: ")
#     if password == "secret":
#         print("Вітаю, Оля!")
#     else:
#         print("Невірний пароль")
# else:
#     print("Користувача не знайдено")

# text = input("Введи число: ")
# if text.isdigit():
#     if int(text) % 2 == 0:
#         print("Парне")
#     else:
#         print("Непарне")
# else:
#     print("Це не число")

# temp = 12
# is_raining = False
# if temp > 0 and not is_raining:
#     print("Їдемо на велосипеді")

# a = int(input("Перше: "))
# b = int(input("Друге: "))
# if a != b:
#     if a < b:
#         print("Менше:", a)
#     else:
#         print("Менше:", b)
# else:
#     print("Числа рівні")

# comment = input("Коментар: ").strip()
# if comment:
#     print("Дякуємо за відгук!")
# else:
#     print("Коментар не може бути порожнім")

# print(bool(0))
# print(bool("False"))
# print(bool(""))
# print(bool(3.5))

# word = "ґанок"
# if "ґ" in word:
#     print("Є ґ")
# else:
#     print("Немає ґ")

# password = input("Пароль: ")
# if "!" in password or "?" in password:
#     print("Є спецсимвол")
# else:
#     print("Додай ! або ?")

# fruit = "слива"
# if fruit == "яблуко" or fruit == "груша":
#     print("Знаю цей фрукт")
# else:
#     print("Не знаю такого фрукта")

# letter = input("Літера: ")
# if len(letter) != 1 or not letter.isalpha():
#     print("Потрібна одна літера")
# elif letter.lower() in "аеиіоуяюєї":
#     print(letter, "— голосна")
# else:
#     print(letter, "— приголосна")

# n = -8
# sign = "від'ємне" if n < 0 else "невід'ємне"
# print(sign)

# points = 3
# word = "бал" if points == 1 else "бали"
# print(points, word)

# stars = int(input("Зірок: "))
# match stars:
#     case 5:
#         print("Чудово")
#     case 4:
#         print("Добре")
#     case 3:
#         print("Нормально")
#     case 1 | 2:
#         print("Погано")
#     case _:
#         print("Невірна оцінка")


# a = float(input("Перше число: "))
# op = input("Операція: ")
# b = float(input("Друге число: "))
# match op:
#     case "+":
#         print(a + b)
#     case "-":
#         print(a - b)
#     case "*":
#         print(a * b)
#     case "/":
#         if b == 0:
#             print("На нуль ділити не можна")
#         else:
#             print(a / b)
#     case _:
#         print("Невідома операція")

# lang = input("Мова: ")
# match lang:
#     case "uk":
#         print("Привіт!")
#     case "en":
#         print("Hello!")
#     case "pl":
#         print("Cześć!")
#     case _:
#         print("?")

# n = int(input("Число: "))
# if n % 2 == 0:
#     print("Парне")
# else:
#     print("Непарне")

# a = int(input("a = "))
# b = int(input("b = "))
# if a > b:
#     print("Більше:", a)
# elif b > a:
#     print("Більше:", b)
# else:
#     print("Числа рівні")

# n = int(input("Число: "))
# if n % 3 == 0 and n % 5 == 0:
#     print("Ділиться і на 3, і на 5")
# else:
#     print("Не ділиться на обидва")

# password = input("Пароль: ")
# if len(password) >= 8:
#     print("Довжина підходить")
# else:
#     print("Закороткий пароль")

# word = input("Слово: ")
# if word.lower() == word.lower()[::-1]:
#     print(word, "— паліндром")
# else:
#     print(word, "— не паліндром")


# weight = float(input("Вага (кг): "))
# height = float(input("Зріст (м): "))
# bmi = weight / height ** 2
# if bmi < 18.5:
#     category = "недостатня вага"
# elif bmi < 25:
#     category = "норма"
# elif bmi < 30:
#     category = "надлишкова вага"
# else:
#     category = "ожиріння"
# print(f"ІМТ: {bmi:.2f} — {category}")

# age = int(input("Вік: "))
# day = input("День: ").lower()
# if age < 6:
#     price = 0
# elif age < 18:
#     price = 80
# elif age >= 65:
#     price = 70
# else:
#     price = 150
# if day == "середа":
#     price = price * 0.8
# print(f"До сплати: {price:.0f} грн")

# scale = input("Шкала (C/F): ").upper()
# value = float(input("Значення: "))
# if scale == "C":
#     print(f"{value * 9 / 5 + 32:.1f} °F")
# elif scale == "F":
#     print(f"{(value - 32) * 5 / 9:.1f} °C")
# else:
#     print("Невідома шкала")

# email = input("Email: ")
# at = email.find("@")
# if email.count("@") == 1 and at > 0 and "." in email[at + 1:]:
#     print("Email коректний")
# else:
#     print("Email некоректний")

# grade = int(input("Оцінка: "))
# if not 1 <= grade <= 12:
#     print("Такої оцінки немає")
# elif grade <= 3:
#     print("Початковий рівень")
# elif grade <= 6:
#     print("Середній рівень")
# elif grade <= 9:
#     print("Достатній рівень")
# else:
#     print("Високий рівень")

# a = float(input("a = "))
# b = float(input("b = "))
# c = float(input("c = "))
# if a < b + c and b < a + c and c < a + b:
#     if a == b == c:
#         kind = "рівносторонній"
#     elif a == b or b == c or a == c:
#         kind = "рівнобедрений"
#     else:
#         kind = "різносторонній"
#     print("Трикутник", kind)
# else:
#     print("Трикутник не існує")

# import math
# a = float(input("a = "))
# b = float(input("b = "))
# c = float(input("c = "))
# d = b ** 2 - 4 * a * c
# print("D =", d)
# if d > 0:
#     x1 = (-b + math.sqrt(d)) / (2 * a)
#     x2 = (-b - math.sqrt(d)) / (2 * a)
#     print(f"x1 = {x1}, x2 = {x2}")
# elif d == 0:
#     print("x =", -b / (2 * a))
# else:
#     print("Коренів немає")

# balance = 5000
# text = input("Сума: ")
# if not text.isdigit():
#     print("Введи число")
# else:
#     amount = int(text)
#     if amount == 0:
#         print("Сума має бути більшою за нуль")
#     elif amount % 100 != 0:
#         print("Сума має бути кратна 100")
#     elif amount > balance:
#         print("Недостатньо коштів")
#     else:
#         balance -= amount
#         print(f"Видано {amount} грн, залишок {balance} грн")

import random
random.seed(7)
computer = random.choice(["камінь", "ножиці", "папір"])
player = input("Твій вибір: ").lower()
print("Комп'ютер:", computer)
if player == computer:
    print("Нічия")
elif (
    (player == "камінь" and computer == "ножиці")
    or (player == "ножиці" and computer == "папір")
    or (player == "папір" and computer == "камінь")
):
    print("Ти переміг!")
else:
    print("Переміг комп'ютер")