# # Заданий рядок
# word = "pynative"
# # Використовуємо зріз із кроком 2
# result = word[::2]
# print(result)  # Виведе: pntv

# def remove_chars(word, n):
#     # Повертаємо частину рядка, починаючи з індексу n до кінця
#     return word[n:]
# # Перевірка згідно з прикладами із завдання:
# print(remove_chars("pynative", 4))  # Виведе: tive
# print(remove_chars("pynative", 2))  # Виведе: native

# def calculate_product_or_sum(a, b):
#      product = a * b
#      if product <= 1000:
#           return product
#      else:
#           return a + b
# a, b = 20, 50
# result = calculate_product_or_sum(a, b)
# print(result)
# a, b = 20, 30
# result = calculate_product_or_sum(a, b)
# print(result)


# print("Printing current and previous number sum in a range(10)")
# # Зберігаємо попереднє число, починаючи з 0
# previous_num = 0
# # Проходимо в циклі від 0 до 9
# for current_num in range(10):
#     # Обчислюємо суму поточного та попереднього числа
#     current_sum = current_num + previous_num
#     # Виводимо результати згідно з очікуваним форматом
#     print(f"Current Number {current_num} Previous Number {previous_num} Sum: {current_sum}")
#     # Оновлюємо попереднє число: тепер поточне стає попереднім для наступного кроку
#     previous_num = current_num

# # n = int(input("Виведи число: "))
# # if n % 2 ==0:
# #     print("Парне")
# # else:
# #      print("Непарне")


# a, b, c =  10, 20, 30
# if a > b and a > c:
#     print(a)
# elif b > a and b > c:
#     print(b)
# else:
#     print(c)

# a = float(input("Перше число: "))
# b = float(input("Друге число: "))
# op = input("Операція (+ - * /): ")

# if op == "+":
#     print(a + b)
# elif op == "-":
#     print(a - b)
# elif op == "*":
#     print(a * b)
# elif op == "/":
#     if b == 0:
#         print("Ділити на нуль не можна")
#     else:
#         print(a / b)
# else:
#     print("Невідома операція")



year = int(input("Рік: "))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Високосний")
else:
    print("Не високосний")
    
