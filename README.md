# Assignment 4: User Class Methods

An object-oriented program for managing user records. It shows the difference between **instance**, **class** and **static** members and includes **unit tests**.

## Project structure
```
user-class-methods/
├── user_management/          # package
│   ├── __init__.py
│   ├── user.py               # User: instance variables and methods
│   ├── user_service.py       # UserService: class attribute and class methods
│   └── user_util.py          # UserUtil: static methods
├── tests/
│   └── test_user.py          # TestUser, TestUserService, TestUserUtil
├── main.py                   # interactive menu (user input)
├── sample_run.txt            # full sample input/output
├── uml_user.png              # UML class diagram
└── README.md
```

## How to run
Python 3.8 or newer is required. No external libraries are needed.

```bash
python main.py              # interactive program
python -m unittest -v       # run all tests
```

## UML Class Diagram
![UML class diagram](uml_user.png)

- Underlined members belong to the class (class attribute, `@classmethod` or `@staticmethod`), not to an object.
- `UserService` **stores** 0..* `User` objects in its `users` dictionary (aggregation).
- `UserUtil` **uses** `UserService` to make sure a generated id is not already taken.

## Classes and methods

### 1. `User` (`user_management/user.py`): instance variables and methods
Each `User` object has its own data.

| Member | Description |
|--------|-------------|
| `user_id: int` | Unique identifier |
| `name`, `surname: str` | First and last name |
| `email: str` | Email address |
| `password: str` | Password |
| `birthday: datetime` | Date of birth |
| `__init__(user_id, name, surname, birthday, email=None, password=None)` | Creates a user. `email` and `password` are optional so they can be generated later with `UserUtil` |
| `get_details()` | Returns a formatted string with id, full name, email, birthday and age. The password is not shown |
| `get_age(today=None)` | Returns the age in full years. It accounts for whether the birthday has already passed this year. `today` can be passed in tests |

### 2. `UserService` (`user_management/user_service.py`): class attribute and class methods
`users` is a **class attribute**, a single dictionary `{user_id: User}` shared by the whole class. All methods are `@classmethod`, so no `UserService` object is needed: `UserService.add_user(u)`.

| Method | Description |
|--------|-------------|
| `add_user(user)` | Adds a user. Raises `ValueError` if the id already exists |
| `find_user(user_id)` | Returns the `User`, or `None` if not found |
| `delete_user(user_id)` | Deletes the user. Returns `True` or `False` |
| `update_user(user_id, user_update)` | Copies every **non-None** attribute of the `user_update` object into the stored user. `user_id` never changes. Returns the updated user, or `None` |
| `get_number()` | Returns the number of users |

### 3. `UserUtil` (`user_management/user_util.py`): static methods
Helper functions that need neither an object nor the class, so they are `@staticmethod`.

| Method | Description |
|--------|-------------|
| `generate_user_id()` | 9-digit id: the first 2 digits are the current year (`26` for 2026), followed by 7 random digits. It is unique among the users in `UserService` |
| `generate_password(length=12)` | Random password of at least 8 characters, always with uppercase, lowercase, digit and special character |
| `is_strong_password(password)` | `True` if the password has 8+ characters, uppercase, lowercase, a digit and a special character |
| `generate_email(name, surname, domain)` | `("John", "Doe", "domain.com")` gives `john.doe@domain.com`. Spaces and symbols are removed |
| `validate_email(email)` | Checks the format `name.surname@domain.com` with a regular expression |

### Usage example
```python
from datetime import datetime
from user_management import User, UserService, UserUtil

user = User(UserUtil.generate_user_id(), "John", "Doe", datetime(2000, 5, 20))
user.email = UserUtil.generate_email("John", "Doe", "domain.com")
user.password = UserUtil.generate_password()

UserService.add_user(user)
print(UserService.find_user(user.user_id).get_details())
UserService.update_user(user.user_id, User(None, "Johnny", None, None))
print(UserService.get_number())   # 1
```

## Unit tests (`tests/test_user.py`)
25 tests in three classes. `UserService.users` is cleared before each test so that tests don't affect each other.

**TestUser** (6): constructor, `get_age` before, on and after the birthday, `get_details` content, password hidden.

**TestUserService** (10): `users` is a class attribute, add, duplicate id raises an error, find, find missing user, delete, delete missing user, update (only non-None fields change, id stays the same), update missing user, `get_number`.

**TestUserUtil** (9): id has 9 digits and starts with the year, 1000 generated ids are all unique, generated passwords are strong, strong and weak passwords (too short / no upper / no lower / no digit / no special), `generate_email` including cleaning of symbols, valid and invalid emails.

```
$ python -m unittest
.........................
----------------------------------------------------------------------
Ran 25 tests in 0.006s

OK
```

## Sample run
The menu is shown before every choice. It is omitted below for brevity. The full output is in [`sample_run.txt`](sample_run.txt).

```
===== User Management =====
1 - Add user
2 - Find user
3 - Update user
4 - Delete user
5 - List all users
6 - Check password strength
7 - Validate email
0 - Exit
Choose: 1

Name: Aigerim
Surname: Sadykova
Birthday (YYYY-MM-DD): 2006-03-15

User added:
ID: 263160530
Name: Aigerim Sadykova
Email: aigerim.sadykova@university.kg
Birthday: 2006-03-15
Age: 20
Generated password: f0@@HGgWgrjQ

Choose: 1

Name: Timur
Surname: Asanov
Birthday (YYYY-MM-DD): 2003-07-09

User added:
ID: 261138156
Name: Timur Asanov
Email: timur.asanov@university.kg
Birthday: 2003-07-09
Age: 23
Generated password: Le0GpyIdT8_e

Choose: 5

------------------------------
ID: 263160530
Name: Aigerim Sadykova
Email: aigerim.sadykova@university.kg
Birthday: 2006-03-15
Age: 20
------------------------------
ID: 261138156
Name: Timur Asanov
Email: timur.asanov@university.kg
Birthday: 2003-07-09
Age: 23

Total users: 2

Choose: 2

User ID: 261138156
ID: 261138156
Name: Timur Asanov
Email: timur.asanov@university.kg
Birthday: 2003-07-09
Age: 23

Choose: 3

User ID: 263160530
Leave a field empty to keep the old value.
New name: Aizhan
New surname: 
New email: aizhan.sadykova@university.kg

Updated:
ID: 263160530
Name: Aizhan Sadykova
Email: aizhan.sadykova@university.kg
Birthday: 2006-03-15
Age: 20

Choose: 4

User ID: 261138156
User deleted.

Choose: 2

User ID: 261138156
User not found.

Choose: 5

------------------------------
ID: 263160530
Name: Aizhan Sadykova
Email: aizhan.sadykova@university.kg
Birthday: 2006-03-15
Age: 20

Total users: 1

Choose: 6

Password to check: qwerty123
Weak password

Choose: 6

Password to check: Qwerty12!
Strong password

Choose: 7

Email to check: aigerim.sadykova@university.kg
Valid email

Choose: 7

Email to check: aigerim@@mail
Invalid email

Choose: 0
Goodbye!
```
