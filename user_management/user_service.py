class UserService:
    """Manages all users. `users` is a CLASS attribute: it is shared by the
    whole class, so all methods are class methods (no object is needed)."""

    users = {}   # {user_id: User}

    @classmethod
    def add_user(cls, user):
        """Adds a User. Raises ValueError if the user_id already exists."""
        if user.user_id in cls.users:
            raise ValueError(f"User with id {user.user_id} already exists")
        cls.users[user.user_id] = user

    @classmethod
    def find_user(cls, user_id):
        """Returns the User with this id, or None if not found."""
        return cls.users.get(user_id)

    @classmethod
    def delete_user(cls, user_id):
        """Removes the user. Returns True if deleted, False if not found."""
        if user_id in cls.users:
            del cls.users[user_id]
            return True
        return False

    @classmethod
    def update_user(cls, user_id, user_update):
        """Copies every attribute of `user_update` that is not None
        (except user_id) into the stored user.
        Returns the updated User, or None if the id was not found."""
        user = cls.users.get(user_id)
        if user is None:
            return None
        for field in ("name", "surname", "email", "password", "birthday"):
            value = getattr(user_update, field, None)
            if value is not None:
                setattr(user, field, value)
        return user

    @classmethod
    def get_number(cls):
        """Returns the number of users."""
        return len(cls.users)
