full_name = input("Введите ФИО через пробел: ")
words = full_name.split()
formatted_words = [word.capitalize() for word in words]
formatted_name = " ".join(formatted_words)
print(f"Добро пожаловать {formatted_name}")