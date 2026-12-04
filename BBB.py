# for i in range(1, 21):
#     if i % 2 == 0:
#         print(i)

# for i in range(2, 21, 2):
#     print(i)

# n = 5
# result = 1
# for i in range(1, n + 1):
#     result *= i
# print(result)   # 120

# secret = 42
# attempts = 0
# while True:
#     guess = int(input("Твоє число: "))
#     attempts += 1
#     if guess < secret:
#         print("Більше")
#     elif guess > secret:
#         print("Менше")
#     else:
#         print("Вгадав за", attempts, "спроб!")
#         break

# n = 1234
# total = 0
# while n > 0:
#     total += n % 10
# #     n = n // 10
# # print(total)   # 10

# # # Альтернатива через рядок:
# print(sum(int(d) for d in str(1234)))

# for i in range(1, 5):
#     print("*" * i)

# # Або через вкладені цикли:
# for i in range(1, 5):
#     for j in range(i):
#         print("*", end="")
#     print()

# def greet(name):              # name — ПАРАМЕТР (змінна-«слот» для вхідних даних)
#     print("Привіт,", name)

# greet("Оля")                  # "Оля" — АРГУМЕНТ (конкретне значення, яке кладемо у слот)
# greet("Іван")

# def say(word):
#     print(word + "!!!")

# say("Ура")
# say("Клас")

def rect(width, height):
    print("Периметр:", 2 * (width + height))

rect(3, 4)
rect(height=4, width=3)   # той самий результат