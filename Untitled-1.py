text = input("Введите произвольный текст: ")
replace_input = input("Введите две строки через пробел (строка1 строка2): ")
parts = replace_input.split(maxsplit=1)
if len(parts) == 2:
    str1, str2 = parts
    # Метод replace ищет str1 и меняет на str2
    new_text = text.replace(str1, str2)
    print(f"Отформатированный текст: {new_text}")
else:
    print("Ошибка: нужно ввести ровно две строки.")