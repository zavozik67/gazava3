import math

user_input = input("Введите выражение (число1 знак число2): ").split()

if len(user_input) == 3:
    try:
        num1 = float(user_input[0])
        op = user_input[1]
        num2 = float(user_input[2])
        
        match op:
            case "+": print(f"Результат: {num1 + num2}")
            case "-": print(f"Результат: {num1 - num2}")
            case "*": print(f"Результат: {num1 * num2}")
            case "/": 
                if num2 != 0: print(f"Результат: {num1 / num2}")
                else: print("Ошибка: деление на ноль!")
            case "%": 
                if num2 != 0: print(f"Результат: {num1 % num2}")
                else: print("Ошибка: деление на ноль!")
            case "//": 
                if num2 != 0: print(f"Результат: {num1 // num2}")
                else: print("Ошибка: деление на ноль!")
            case "**": print(f"Результат: {num1 ** num2}")
            case "%%": print(f"Результат: {num1 * num2 / 100}")
            case "/**": print(f"Результат: {math.sqrt(num1)}")
            case _: print("Неизвестный оператор")
            
    except ValueError:
        print("Ошибка: введите корректные числа!")
else:
    print("Ошибка: неверный формат ввода.")