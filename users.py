import json
users = []
def add_user(name, age, email):
    found = False
    for user in users:
        if email == user["email"]:
            print("Пользователь с таким email уже существует")
            found = True
            break
    if not found:
        users.append({
                    "name":name,
                    "age":age,
                    "email":email                        
                    })
        print("Пользователь успешно добавлен!")

def show_users():
    if not users:
        print("Данные в users пустые!")
    else:
        for user in users:
            print(f"""Имя: {user["name"]}
Возраст: {user["age"]}
Email: {user["email"]}
----------------""")
def find_user(name):
    if not users:
        print("Данные в users пустые!")
        return
    found = False

    for user in users:
        if name == user["name"]:
            print(f"""Имя: {user["name"]}
Возраст: {user["age"]}
Email: {user["email"]}
----------------""")
            found = True
            break
    if not found:
        print("Пользователь не найден")
            
def delete_user(name):
    if not users:
        print("Данные в users пустые!")
        return
    found = False
    for user in users:
        if name == user["name"]:
            users.remove(user)
            print("Пользователь был удален!")
            found = True
            break
            
    if not found:
        print("Пользователь не найден")


def save_users():
    with open("users.json", "w", encoding="utf-8") as file:
        json.dump(users, file, ensure_ascii=False, indent=4)
    print("Данные успешно сохранены!")


def load_users():
    try:
        with open("users.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Файл не найден!")
        return []
    except json.JSONDecodeError:
        print("Файл повреждён или содержит неправильные данные!")
        return []


def edit_user(email):
    new_name = ""
    found = False
    for user in users:
        if user["email"] == email:
            found = True
            new_name = input("Введите новое имя: ").strip()
            if new_name:
                user["name"] = new_name
                break
    if not found:
        print("Такой пользователь не найден")

    elif not new_name:
        print("Введите имя пользователя")
    else:
        save_users()
    