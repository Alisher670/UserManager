import users

users.users = users.load_users()
while True:
    client = input("""\
===== USER MANAGER =====

1. Добавить пользователя
2. Показать всех пользователей
3. Найти пользователя 
4. Удалить пользователя
5. Сохранить данные
6. Редактировать пользователя
0. Выход

Выберите действие: """)
    if client == "0":
        print("Программа закрыта!")
        break

    elif client == "1":
        print("Добавление пользователя")
        while True:
            name = input("Введите имя: ").strip()
            if name:
                break    
        while True:
            email = input("Введите почту!").strip()
            if email and email.endswith("@gmail.com") and email.removesuffix("@gmail.com"):
                break
            else:
                print("Введите почту test@gmail.com")
        while True:
            try:
                age = int((input("Введите возраст: ")))    
            except ValueError:
                print("Возраст это целое число!")
            else:
                if age < 1 or age > 120:
                    print("Возраст должен быть от 1 до 120!")
                else:
                    users.add_user(name, age, email)
                    break
    elif client == "2":
        users.show_users()
    elif client == "3":
        print("Поиск пользователя")
        name = input("Введите имя пользователя: ")
        users.find_user(name)
    elif client == "4":
        print("Удалить пользователя")
        name = input("Введите имя пользователя: ")
        users.delete_user(name)
    elif client == "5":
        users.save_users()
    elif client == "6":
        email = input("Введите почту пользователя: ").strip()
        users.edit_user(email)
    else:
        print("Введите ниже перечисленные команды!")
