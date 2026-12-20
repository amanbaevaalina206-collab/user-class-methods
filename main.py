from datetime import datetime

from user_management import User, UserService, UserUtil

DOMAIN = "university.kg"


def read_date(prompt):
    while True:
        try:
            return datetime.strptime(input(prompt).strip(), "%Y-%m-%d")
        except ValueError:
            print("Use the format YYYY-MM-DD, e.g. 2006-03-15")


def read_id(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        return None


def add_user():
    name = input("Name: ").strip()
    surname = input("Surname: ").strip()
    birthday = read_date("Birthday (YYYY-MM-DD): ")
    user = User(UserUtil.generate_user_id(), name, surname, birthday)
    user.email = UserUtil.generate_email(name, surname, DOMAIN)
    user.password = UserUtil.generate_password()
    UserService.add_user(user)
    print("\nUser added:")
    print(user.get_details())
    print(f"Generated password: {user.password}")


def find_user():
    user = UserService.find_user(read_id("User ID: "))
    print(user.get_details() if user else "User not found.")


def update_user():
    user_id = read_id("User ID: ")
    if UserService.find_user(user_id) is None:
        print("User not found.")
        return
    print("Leave a field empty to keep the old value.")
    name = input("New name: ").strip() or None
    surname = input("New surname: ").strip() or None
    email = input("New email: ").strip() or None
    if email and not UserUtil.validate_email(email):
        print("Invalid email, it will not be changed.")
        email = None
    update = User(None, name, surname, None, email=email)
    print("\nUpdated:")
    print(UserService.update_user(user_id, update).get_details())


def delete_user():
    ok = UserService.delete_user(read_id("User ID: "))
    print("User deleted." if ok else "User not found.")


def list_users():
    if not UserService.users:
        print("No users yet.")
    for user in UserService.users.values():
        print("-" * 30)
        print(user.get_details())
    print(f"\nTotal users: {UserService.get_number()}")


def check_password():
    pw = input("Password to check: ")
    print("Strong password" if UserUtil.is_strong_password(pw) else "Weak password")


def check_email():
    email = input("Email to check: ")
    print("Valid email" if UserUtil.validate_email(email) else "Invalid email")


MENU = {
    "1": ("Add user", add_user),
    "2": ("Find user", find_user),
    "3": ("Update user", update_user),
    "4": ("Delete user", delete_user),
    "5": ("List all users", list_users),
    "6": ("Check password strength", check_password),
    "7": ("Validate email", check_email),
}


def main():
    while True:
        print("\n===== User Management =====")
        for key, (title, _) in MENU.items():
            print(f"{key} - {title}")
        print("0 - Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice in MENU:
            print()
            MENU[choice][1]()
        else:
            print("Unknown option.")


if __name__ == "__main__":
    main()
