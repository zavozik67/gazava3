text = input("Введите произвольный текст: ")
word = input("Введите слово для поиска: ")

if word in text:
    count = text.count(word)
    print(f"Слово '{word}' есть в тексте. Встречается {count} раз(а).")
else:
    print(f"Слова '{word}' нет в тексте.")