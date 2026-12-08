print("--- Регистрация ---")
password1 = input("Придумайте пароль: ")
password2 = input("Подтвердите пароль: ")

if password1 == password2:
    print("\n--- Авторизация ---")
    login_pass = input("Введите пароль для входа: ")
    if login_pass == password1:
        print("Access")
    else:
        print("Denied")
else:
    print("Ошибка: Пароли при регистрации не совпадают!")