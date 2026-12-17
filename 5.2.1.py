#На вхід програми подається один рядок з цілими числами.
#Числа розділені пропусками.
numbers = list(map(int, input("Введіть числа через пробіл: ").split()))
total_sum = sum(numbers)
print("Сума чисел:", total_sum)
