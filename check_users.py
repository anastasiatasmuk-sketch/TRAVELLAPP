from database.mongo_connection import db

def show_all_users():
    print("\n--- СПИСОК КОРИСТУВАЧІВ У БАЗІ ДАНИХ ---")
    # Шукаємо всіх користувачів у колекції 'users'
    users = db.users.find()
    
    count = 0
    for user in users:
        count += 1
        print(f"Користувач №{count}:")
        print(f"  Ім'я:     {user.get('name')}")
        print(f"  Пошта:    {user.get('email')}")
        print(f"  Пароль:   {user.get('password')}")
        print("-" * 40)
        
    if count == 0:
        print("База даних пуста! Жодного користувача ще не зареєстровано.")

if __name__ == "__main__":
    show_all_users()