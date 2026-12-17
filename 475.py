#Напишіть програму, яка приймає на вхід список
#чисел в одному рядку і виводить на екран в
#один рядок значення, які повторюються в ньому
#більш ніж один раз. Виведені числа не повинні
#повторюватися, порядок їх виведення маж бути за зростанням.


numbers = list(map(int, input().split()))
duplicates = []
for num in set(numbers):
    if numbers.count(num) > 1:
        duplicates.append(num)

duplicates.sort()
print(*duplicates)
