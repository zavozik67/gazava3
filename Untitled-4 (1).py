text = input("Введите произвольный текст: ")
range_input = input("Введите диапазон (от какого до какого символа через пробел): ")
start, end = map(int, range_input.split())
substring = text[start-1 : end]
print(f"Выделенная подстрока: {substring}")