# city = "Київ"
# dish = 'вареники'
# price = "125"
# print(city, dish, price)
# # print(type(city), type(price))

# print('Ресторан "Пузата хата" відкритий з 8:00')
# # # print("Ресторан 'Пузата хата' відкритий з 8:00")

# # print("Ім'я: Тарас, прізвище: Шевченко")

# # print("Хліб\nМолоко\nЯйця")

# poem = """Реве та стогне Дніпр широкий,
# Сердитий вітер завива."""
# print(poem)

# city = "Одеса"
# street = "Дерибасівська"
# # print(city + " вул. " + street)

# print("~" * 30)

# print(len("Слава Україні!"))

# word = "Програмування"
# print(word[:7])

# car = "AA1234BC"
# print(car[:2])
# print(car[2:6])
# print(car[-2:])

# print("Слава"[::-1])

# secret = "К1и2ї3в4"
# print(secret[::2])

# word = "Пайтон"
# word = word[:1] + "і" + word[3:]
# print(word)

# date = "12.11.2026"
# print(date[6:] + "-" + date[3:5] + "-" + date[:2])

# print("київ".upper())

# text = "  hello world  "
# print(text.strip().title())

# today = "Сьогодні дощ, завтра дощ"
# print(today.replace("дощ", "сонце"))

# city = input("Місто: ")
# print("Місто: " + city.strip().capitalize())

# title = "Мій Звіт За Листопад"
# print(title.lower().replace(" ", "_") + ".txt")

# print("ха-ха-ха-ха".replace("ха", "хі", 2))

# print("молоко".count("о"))

# file = "report.docx"
# print(file.endswith(".docx"))
# print(file.startswith("rep"))

# print("Я люблю Python".find("Python"))

# phrase = "Ми хочемо миру"
# print("мир" in phrase)
# print("Мир" in phrase)

# email = input("Email: ")
# at = email.find("@")
# print("Логін:", email[:at])
# print("Домен:", email[at + 1:])

# year = input("Рік: ")
# print("Лише цифри:", year.isdigit())
# print("Символів:", len(year))

# print("червоний,жовтий,зелений".split(","))

# print(len("Мама мила раму дуже довго".split()))

# print(len("Мама мила раму дуже довго".split()))

# print(" | ".join(["Python", "JavaScript", "Go"]))

# surname, name, patronymic = "Шевченко Тарас Григорович".split()
# print(name, surname)

# date = input("Дата: ")
# print(".".join(date.split("-")))

# a, b, c = input("Оцінки: ").split()
# total = int(a) + int(b) + int(c)
# print("Сума:", total)
# print("Середнє:", round(total / 3, 1))

# product = "Ноутбук"
# price = 24999
# print(f"{product} коштує {price} грн")

# print(f"{2 / 3:.2f}")

# print(f"{1500000:,} грн")

# print(f"{'Python':-^20}")

# name = input("Ім'я: ")
# score = float(input("Бал: "))
# print(f"Студент: {name} | Бал: {score:.2f}")

# print(f"{'Кава':<12}{65:>8.2f}")
# print(f"{'Круасан':<12}{48.5:>8.2f}")

# print("ля-" * 3)

# print(len("Харків — місто студентів"))

# word = "Батьківщина"
# print(word.upper())
# print(word[:7])

# print("Я вивчаю Java".replace("Java", "Python"))

# surname, name, patronymic = input("ПІБ: ").split()
# print(f"{surname} {name[0]}. {patronymic[0]}.")

# card = "4149 6090 1234 5678"
# print("**** " * 3 + card[-4:])

# phone = "+38 (067) 555-12-34"
# digits = phone.replace("+", "").replace(" ", "").replace("(", "").replace(")", "").replace("-", "")
# print(digits)

# year, month, day = "2026-11-12".split("-")
# print(f"{day}.{month}.{year}")

# text = "Я люблю програмувати на Python"
# print("Слів:", len(text.split()))
# print("Символів без пробілів:", len(text.replace(" ", "")))

# total = float(input("Сума покупки: "))
# discount = total * 0.15
# print(f"Знижка: {discount:,.2f} грн")
# print(f"До сплати: {total - discount:,.2f} грн")

# filename = "Звіт_Листопад.PDF"
# print(filename.lower().endswith(".pdf"))
# print(filename[:filename.find(".")])

# name = input("Ім'я: ")
# surname = input("Прізвище: ")
# year = input("Рік народження: ")
# login = name[0].lower() + surname.lower() + year[-2:]
# print(f"Логін: {login}")
# print(f"Email: {login}@school.ua")

# sum1 = 28.5 * 2
# sum2 = 189.9 * 1
# sum3 = 42 * 3
# total = sum1 + sum2 + sum3
# print(f"{'Товар':<10}{'К-сть':>6}{'Сума':>10}")
# print(f"{'Хліб':<10}{2:>6}{sum1:>10.2f}")
# print(f"{'Сир':<10}{1:>6}{sum2:>10.2f}")
# print(f"{'Яблука':<10}{3:>6}{sum3:>10.2f}")
# print("-" * 26)
# print(f"{'Разом':<16}{total:>10.2f}")

# phrase = input("Фраза: ")
# print(phrase[::-1].upper().replace(" ", "_"))

record = "Оля Коваленко;20;Київ;87.456"
name, age, city, score = record.split(";")
print(f"{name} ({age} р., {city}) — бал {float(score):.1f}")