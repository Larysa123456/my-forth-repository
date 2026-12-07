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

month = int(input("Місяць: "))
if month <= 2:
    print("Зима")
elif month <= 5:
    print("Весна")
elif month <= 8:
    print("Літо")
elif month <= 11:
    print("Осінь")
elif month == 12:
    print("Зима")
else:
    print("Такого місяця немає")
