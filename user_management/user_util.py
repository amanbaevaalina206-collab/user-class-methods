import random
import re
import string
from datetime import datetime

from .user_service import UserService


class UserUtil:
    """Helper functions. They don't need an object or the class itself,
    so they are static methods."""

    SPECIAL_CHARS = "!@#$%^&*()-_=+?"
    EMAIL_PATTERN = re.compile(
        r"^[a-z0-9]+(\.[a-z0-9]+)*@[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}$",
        re.IGNORECASE,
    )

    @staticmethod
    def generate_user_id():
        """9-digit id: 2 digits of the current year + 7 random digits.
        Repeats until the id is not used by any user in UserService."""
        year = datetime.now().strftime("%y")
        while True:
            user_id = int(year + "".join(random.choices(string.digits, k=7)))
            if user_id not in UserService.users:
                return user_id

    @staticmethod
    def generate_password(length=12):
        """Random password: at least 8 chars, with upper, lower, digit and special."""
        length = max(length, 8)
        chars = [
            random.choice(string.ascii_uppercase),
            random.choice(string.ascii_lowercase),
            random.choice(string.digits),
            random.choice(UserUtil.SPECIAL_CHARS),
        ]
        pool = string.ascii_letters + string.digits + UserUtil.SPECIAL_CHARS
        chars += random.choices(pool, k=length - len(chars))
        random.shuffle(chars)
        return "".join(chars)

    @staticmethod
    def is_strong_password(password):
        """True if the password has 8+ chars, upper, lower, digit and special char."""
        if not isinstance(password, str) or len(password) < 8:
            return False
        return (any(c.isupper() for c in password)
                and any(c.islower() for c in password)
                and any(c.isdigit() for c in password)
                and any(not c.isalnum() for c in password))

    @staticmethod
    def generate_email(name, surname, domain):
        """'John', 'Doe', 'domain.com' -> 'john.doe@domain.com'"""
        clean = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
        return f"{clean(name)}.{clean(surname)}@{domain.lower()}"

    @staticmethod
    def validate_email(email):
        """True if the email looks like name.surname@domain.com"""
        return isinstance(email, str) and bool(UserUtil.EMAIL_PATTERN.match(email))
