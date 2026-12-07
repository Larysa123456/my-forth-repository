# capitals = {"Україна": "Київ", "Франція": "Париж", "Японія": "Токіо"}
# print(capitals["Франція"])

# book = {"title": "Кобзар", "author": "Тарас Шевченко", "year": 1840}
# print(f"«{book['title']}», {book['author']}, {book['year']}")

# stock = {"яблука": 50, "груші": 0}
# print(stock.get("банани", 0))

# print(len({"a": 1, "b": 2, "a": 3}))

weather = {"Київ": 5, "Львів": 3, "Одеса": 9}
city = input("Місто: ")
print("Температура:", weather.get(city, "немає даних"))
