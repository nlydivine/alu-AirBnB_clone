#!/usr/bin/python3
"""Unit tests for the BaseModel class."""
import unittest
import os
from datetime import datetime
from models.base_model import BaseModel
from models import storage


class TestBaseModel(unittest.TestCase):
    """Test cases for the BaseModel class."""

    def setUp(self):
        """Set up a BaseModel instance before each test."""
        self.model = BaseModel()

    def tearDown(self):
        """Remove file.json after each test to keep tests isolated."""
        try:
            os.remove("file.json")
        except FileNotFoundError:
            pass

    def test_id_is_string(self):
        """Test that id is a string."""
        self.assertIsInstance(self.model.id, str)

    def test_id_is_unique(self):
        """Test that each instance gets a unique id."""
        model2 = BaseModel()
        self.assertNotEqual(self.model.id, model2.id)

    def test_created_at_is_datetime(self):
        """Test that created_at is a datetime object."""
        self.assertIsInstance(self.model.created_at, datetime)

    def test_updated_at_is_datetime(self):
        """Test that updated_at is a datetime object."""
        self.assertIsInstance(self.model.updated_at, datetime)

    def test_str_representation(self):
        """Test the __str__ output format."""
        s = str(self.model)
        self.assertIn("[BaseModel]", s)
        self.assertIn(self.model.id, s)

    def test_save_updates_updated_at(self):
        """Test that save() updates the updated_at attribute."""
        old_updated = self.model.updated_at
        self.model.save()
        self.assertGreater(self.model.updated_at, old_updated)

    def test_to_dict_returns_dict(self):
        """Test that to_dict() returns a dictionary."""
        d = self.model.to_dict()
        self.assertIsInstance(d, dict)

    def test_to_dict_contains_class(self):
        """Test that to_dict() includes __class__ key."""
        d = self.model.to_dict()
        self.assertEqual(d["__class__"], "BaseModel")

    def test_to_dict_dates_are_strings(self):
        """Test that created_at and updated_at are ISO strings in to_dict."""
        d = self.model.to_dict()
        self.assertIsInstance(d["created_at"], str)
        self.assertIsInstance(d["updated_at"], str)

    def test_recreate_from_dict(self):
        """Test recreating an instance from a dictionary."""
        d = self.model.to_dict()
        model2 = BaseModel(**d)
        self.assertEqual(self.model.id, model2.id)
        self.assertIsInstance(model2.created_at, datetime)
        self.assertIsNot(self.model, model2)

    def test_kwargs_no_class_attribute(self):
        """Test that __class__ from kwargs is not set as an attribute."""
        d = self.model.to_dict()
        model2 = BaseModel(**d)
        self.assertNotIn("__class__", model2.__dict__)


class TestBaseModelDocstrings(unittest.TestCase):
    """Tests for BaseModel documentation."""

    def test_module_docstring(self):
        """Test that the module has a docstring."""
        import models.base_model as bm
        self.assertIsNotNone(bm.__doc__)

    def test_class_docstring(self):
        """Test that BaseModel has a docstring."""
        self.assertIsNotNone(BaseModel.__doc__)

    def test_init_docstring(self):
        """Test that __init__ has a docstring."""
        self.assertIsNotNone(BaseModel.__init__.__doc__)

    def test_save_docstring(self):
        """Test that save has a docstring."""
        self.assertIsNotNone(BaseModel.save.__doc__)

    def test_to_dict_docstring(self):
        """Test that to_dict has a docstring."""
        self.assertIsNotNone(BaseModel.to_dict.__doc__)


if __name__ == "__main__":
    unittest.main()

