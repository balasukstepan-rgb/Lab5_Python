#Для введеної послідовності унікальних цілих чисел,
#поміняйте місцями мінімальний та максимальний елементи
#цієї послідовності. Надрукуйте отриманий список.

numbers = list(map(int, input("Введіть цілі числа через пробіл: ").split()))
min_index = numbers.index(min(numbers))
max_index = numbers.index(max(numbers))
numbers[min_index], numbers[max_index] = numbers[max_index], numbers[min_index]
print("Отриманий список:", *numbers)
