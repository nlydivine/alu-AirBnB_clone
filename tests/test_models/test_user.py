#!/usr/bin/python3
"""Unit tests for the User class."""
import unittest
import os
from models.user import User
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage


class TestUser(unittest.TestCase):
    """Test cases for the User class."""

    def setUp(self):
        """Set up a User instance before each test."""
        self.user = User()

    def tearDown(self):
        """Remove file.json after each test."""
        try:
            os.remove("file.json")
        except FileNotFoundError:
            pass
        FileStorage._FileStorage__objects = {}

    def test_user_inherits_basemodel(self):
        """Test that User inherits from BaseModel."""
        self.assertIsInstance(self.user, BaseModel)

    def test_email_default(self):
        """Test that email defaults to empty string."""
        self.assertEqual(User.email, "")

    def test_password_default(self):
        """Test that password defaults to empty string."""
        self.assertEqual(User.password, "")

    def test_first_name_default(self):
        """Test that first_name defaults to empty string."""
        self.assertEqual(User.first_name, "")

    def test_last_name_default(self):
        """Test that last_name defaults to empty string."""
        self.assertEqual(User.last_name, "")

    def test_user_has_id(self):
        """Test that User instance has an id."""
        self.assertTrue(hasattr(self.user, "id"))

    def test_user_to_dict_class(self):
        """Test that to_dict includes User as class name."""
        d = self.user.to_dict()
        self.assertEqual(d["__class__"], "User")

    def test_user_save(self):
        """Test that save persists the User."""
        self.user.save()
        self.assertTrue(os.path.exists("file.json"))


class TestUserDocstrings(unittest.TestCase):
    """Tests for User documentation."""

    def test_module_docstring(self):
        """Test that the module has a docstring."""
        import models.user as u
        self.assertIsNotNone(u.__doc__)

    def test_class_docstring(self):
        """Test that User has a docstring."""
        self.assertIsNotNone(User.__doc__)


if __name__ == "__main__":
    unittest.main()

