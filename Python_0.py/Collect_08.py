# seasons = ("зима", "весна", "літо", "осінь")
# print(seasons)
# print(len(seasons))

# movie = ("Тіні забутих предків",)
# print(movie)
# print(type(movie))

# prices = (120, 85, 240, 60)
# print(prices[0])
# print(prices[-1])
# print(max(prices))
# print(sum(prices))

# marks = (9, 11, 7, 12, 11, 11)
# print("11 трапляється", marks.count(11), "рази")
# print("Перша 12: індекс", marks.index(12))

route = ("Київ", "Житомир", "Рівне", "Львів")
for i, city in enumerate(route, start=1):
    print(f"{i}. {city}")
