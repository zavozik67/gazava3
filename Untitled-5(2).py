text = input("Введите произвольный текст: ")
word = input("Введите слово для поиска: ")

count = text.count(word)
first_index = text.find(word)
if count > 0:
    print(f"Слово встречается {count} раз(а).")
    print(f"Индекс первого вхождения: {first_index}")
else:
    print("Слово не найдено.")
new_text = text.replace(word, "")
print(f"Текст без этого слова: {new_text}")