#Сформувати масив із 21 цілих додатних та від’ємних чисел,
#використовуючи функцію random модуля random. Знайти добуток
#2-го, 4-го,  6-го додатного елемента масиву.

import random
array = [random.randint(-100, 100) for _ in range(21)]
print("Згенерований масив:", array)
positive_numbers = [num for num in array if num > 0]
print("Додатні елементи масиву:", positive_numbers)

if len(positive_numbers) >= 6:
    p2 = positive_numbers[1]
    p4 = positive_numbers[3]
    p6 = positive_numbers[5]
    
    product = p2 * p4 * p6
    print(f"Добуток додатних елементів: {product}")
else:
    print("У масиві недостатньо додатних елементів (менше 6).")
