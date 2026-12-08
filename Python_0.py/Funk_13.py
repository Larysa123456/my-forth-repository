# f = open("name.txt", "w", encoding="utf-8")
# f.write("Оля")
# f.close()
# f = open("name.txt", encoding="utf-8")
# print(f.read())
# f.close()

# with open("city.txt", "w", encoding="utf-8") as f:
#     f.write("Моє улюблене місто — Одеса")

# with open("city.txt", encoding="utf-8") as f:
#     print(f.read())

# with open("test.txt", "w", encoding="utf-8") as f:
#     f.write("перевірка")
# print(f.closed)

# try:
#     with open("nonexistent.txt", encoding="utf-8") as f:
#         print(f.read())
# except FileNotFoundError:
#     print("Файл не знайдено")

with open("motto.txt", "w", encoding="utf-8") as f:
    f.write("Python — це просто!")

with open("motto.txt", encoding="utf-8") as f:
    text = f.read()
print("Символів:", len(text))

