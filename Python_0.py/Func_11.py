# def multiply(*nums):
#     result = 1
#     for n in nums:
#         result *= n
#     return result
# print(multiply(2, 3, 4))
# print(multiply())

# def count_args(*args):
#     return len(args)
# print(count_args("a", 1, True))

# def shopping_list(*items):
#     for i, item in enumerate(items, 1):
#         print(f"{i}. {item}")
# shopping_list("хліб", "молоко", "яйця")

# def max_temp(city, *temps):
#     print(f"{city}: максимум {max(temps)}")
# max_temp("Київ", 3, 7, -1, 5)

def join_words(*words, sep=" "):
    return sep.join(words)
print(join_words("я", "люблю", "Python"))
print(join_words("2026", "11", "12", sep="-"))

