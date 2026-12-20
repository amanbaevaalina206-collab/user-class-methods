from datetime import date, datetime


class User:
    """A single user. All data here are instance variables:
    every User object has its own copy."""

    def __init__(self, user_id, name, surname, birthday, email=None, password=None):
        self.user_id = user_id
        self.name = name
        self.surname = surname
        self.birthday = birthday      # datetime (or date)
        self.email = email
        self.password = password

    def get_details(self):
        """Returns a formatted string with the user's details (password hidden)."""
        birthday = self.birthday.strftime("%Y-%m-%d") if self.birthday else "None"
        return (f"ID: {self.user_id}\n"
                f"Name: {self.name} {self.surname}\n"
                f"Email: {self.email}\n"
                f"Birthday: {birthday}\n"
                f"Age: {self.get_age()}")

    def get_age(self, today=None):
        """Computes the user's age in full years.
        `today` can be passed for testing; by default the current date is used."""
        if self.birthday is None:
            return None
        today = today or date.today()
        if isinstance(today, datetime):
            today = today.date()
        b = self.birthday.date() if isinstance(self.birthday, datetime) else self.birthday
        age = today.year - b.year
        if (today.month, today.day) < (b.month, b.day):   # birthday not reached yet this year
            age -= 1
        return age

    def __str__(self):
        return f"User({self.user_id}, {self.name} {self.surname})"

    def __repr__(self):
        return (f"User(user_id={self.user_id!r}, name={self.name!r}, "
                f"surname={self.surname!r}, birthday={self.birthday!r})")
