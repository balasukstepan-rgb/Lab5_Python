#Вводиться рядок слів, розділених пропусками.
#Знайти найдовше слово і вивести його на екран.
#Розглянути випадок, коли найдовших неоднакових
#слів може бути кілька.
words = input("Введіть рядок слів: ").split()

if words:
    max_length = max(len(word) for word in words)
    longest_words = sorted(list(set(word for word in words if len(word) == max_length)))
    print("Найдовші слова:", *longest_words)

