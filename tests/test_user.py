import unittest
from datetime import date, datetime

from user_management import User, UserService, UserUtil


class TestUser(unittest.TestCase):
    def setUp(self):
        self.user = User(261234567, "John", "Doe", datetime(2000, 5, 20),
                         email="john.doe@example.com", password="Abc123!@")

    def test_init_sets_attributes(self):
        self.assertEqual(self.user.user_id, 261234567)
        self.assertEqual(self.user.name, "John")
        self.assertEqual(self.user.surname, "Doe")
        self.assertEqual(self.user.birthday, datetime(2000, 5, 20))

    def test_get_age_after_birthday(self):
        self.assertEqual(self.user.get_age(today=date(2026, 12, 21)), 26)

    def test_get_age_before_birthday(self):
        self.assertEqual(self.user.get_age(today=date(2026, 5, 19)), 25)

    def test_get_age_on_birthday(self):
        self.assertEqual(self.user.get_age(today=date(2026, 5, 20)), 26)

    def test_get_details_contains_info(self):
        details = self.user.get_details()
        for part in ("261234567", "John Doe", "john.doe@example.com", "2000-05-20"):
            self.assertIn(part, details)

    def test_get_details_hides_password(self):
        self.assertNotIn("Abc123!@", self.user.get_details())


class TestUserService(unittest.TestCase):
    def setUp(self):
        UserService.users.clear()          # start every test with an empty "database"
        self.u1 = User(1, "Aida", "Bekova", datetime(2004, 1, 1))
        self.u2 = User(2, "Timur", "Asanov", datetime(2003, 7, 9))
        UserService.add_user(self.u1)
        UserService.add_user(self.u2)

    def tearDown(self):
        UserService.users.clear()

    def test_users_is_class_attribute(self):
        self.assertIs(UserService.users, UserService().users)

    def test_add_user(self):
        self.assertEqual(UserService.get_number(), 2)
        self.assertIs(UserService.users[1], self.u1)

    def test_add_duplicate_raises(self):
        with self.assertRaises(ValueError):
            UserService.add_user(User(1, "X", "Y", None))

    def test_find_user(self):
        self.assertIs(UserService.find_user(2), self.u2)

    def test_find_missing_user(self):
        self.assertIsNone(UserService.find_user(999))

    def test_delete_user(self):
        self.assertTrue(UserService.delete_user(1))
        self.assertIsNone(UserService.find_user(1))
        self.assertEqual(UserService.get_number(), 1)

    def test_delete_missing_user(self):
        self.assertFalse(UserService.delete_user(999))

    def test_update_user(self):
        update = User(None, "Aidana", None, None, email="aidana.bekova@mail.kg")
        updated = UserService.update_user(1, update)
        self.assertEqual(updated.name, "Aidana")
        self.assertEqual(updated.surname, "Bekova")          # unchanged (None in update)
        self.assertEqual(updated.email, "aidana.bekova@mail.kg")
        self.assertEqual(updated.user_id, 1)                  # id never changes

    def test_update_missing_user(self):
        self.assertIsNone(UserService.update_user(999, User(None, "A", "B", None)))

    def test_get_number(self):
        UserService.add_user(User(3, "Nurlan", "Ibraev", None))
        self.assertEqual(UserService.get_number(), 3)


class TestUserUtil(unittest.TestCase):
    def setUp(self):
        UserService.users.clear()

    def test_generate_user_id_format(self):
        user_id = UserUtil.generate_user_id()
        self.assertIsInstance(user_id, int)
        self.assertEqual(len(str(user_id)), 9)
        self.assertTrue(str(user_id).startswith(datetime.now().strftime("%y")))

    def test_generate_user_id_unique(self):
        ids = {UserUtil.generate_user_id() for _ in range(1000)}
        self.assertEqual(len(ids), 1000)

    def test_generate_password_is_strong(self):
        for _ in range(100):
            pw = UserUtil.generate_password()
            self.assertGreaterEqual(len(pw), 8)
            self.assertTrue(UserUtil.is_strong_password(pw))

    def test_is_strong_password_true(self):
        self.assertTrue(UserUtil.is_strong_password("Qwerty1!"))

    def test_is_strong_password_false(self):
        self.assertFalse(UserUtil.is_strong_password("Qw1!"))          # too short
        self.assertFalse(UserUtil.is_strong_password("qwerty12!"))     # no uppercase
        self.assertFalse(UserUtil.is_strong_password("QWERTY12!"))     # no lowercase
        self.assertFalse(UserUtil.is_strong_password("Qwertyui!"))     # no digit
        self.assertFalse(UserUtil.is_strong_password("Qwerty123"))     # no special char

    def test_generate_email(self):
        self.assertEqual(UserUtil.generate_email("John", "Doe", "domain.com"),
                         "john.doe@domain.com")

    def test_generate_email_cleans_symbols(self):
        self.assertEqual(UserUtil.generate_email("Mary Ann", "O'Brien", "Mail.com"),
                         "maryann.obrien@mail.com")

    def test_validate_email_valid(self):
        self.assertTrue(UserUtil.validate_email("john.doe@domain.com"))
        self.assertTrue(UserUtil.validate_email("aida.bekova@university.kg"))

    def test_validate_email_invalid(self):
        for bad in ("johndoe.com", "john@", "@domain.com", "john doe@domain.com",
                    "john..doe@domain.com", "john.doe@domain", ""):
            self.assertFalse(UserUtil.validate_email(bad), bad)


if __name__ == "__main__":
    unittest.main()
