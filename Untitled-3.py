text = input("Введите произвольный текст: ")
step = int(input("Введите шаг: "))
result = text[::step] 
print(f"Текст с шагом {step}: {result}")