
n = input("Введіть 5 цифр через пробіл: ").split()

reversed_n = sorted(n, reverse=True)

result_number = int("".join(reversed_n))

print("Новий список:", reversed_n)
print("Отримане число:", result_number)
