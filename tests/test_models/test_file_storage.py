#!/usr/bin/python3
"""Unit tests for the FileStorage class."""
import unittest
import os
import json
from models.engine.file_storage import FileStorage
from models.base_model import BaseModel
from models import storage


class TestFileStorage(unittest.TestCase):
    """Test cases for the FileStorage class."""

    def tearDown(self):
        """Remove file.json after each test."""
        try:
            os.remove("file.json")
        except FileNotFoundError:
            pass
        FileStorage._FileStorage__objects = {}

    def test_all_returns_dict(self):
        """Test that all() returns a dictionary."""
        self.assertIsInstance(storage.all(), dict)

    def test_new_adds_object(self):
        """Test that new() adds an object to __objects."""
        obj = BaseModel()
        key = "BaseModel.{}".format(obj.id)
        self.assertIn(key, storage.all())

    def test_save_creates_file(self):
        """Test that save() creates file.json."""
        obj = BaseModel()
        storage.save()
        self.assertTrue(os.path.exists("file.json"))

    def test_save_file_is_valid_json(self):
        """Test that the saved file contains valid JSON."""
        obj = BaseModel()
        storage.save()
        with open("file.json", "r") as f:
            data = json.load(f)
        self.assertIsInstance(data, dict)

    def test_reload_restores_objects(self):
        """Test that reload() restores objects from file.json."""
        obj = BaseModel()
        obj_id = obj.id
        storage.save()
        FileStorage._FileStorage__objects = {}
        storage.reload()
        key = "BaseModel.{}".format(obj_id)
        self.assertIn(key, storage.all())

    def test_reload_no_file_no_error(self):
        """Test that reload() does not raise an error if file doesn't exist."""
        try:
            storage.reload()
        except Exception as e:
            self.fail("reload() raised an exception: {}".format(e))

    def test_key_format(self):
        """Test that keys in __objects follow <class>.<id> format."""
        obj = BaseModel()
        key = "BaseModel.{}".format(obj.id)
        self.assertIn(key, storage.all())


class TestFileStorageDocstrings(unittest.TestCase):
    """Tests for FileStorage documentation."""

    def test_module_docstring(self):
        """Test that the module has a docstring."""
        import models.engine.file_storage as fs
        self.assertIsNotNone(fs.__doc__)

    def test_class_docstring(self):
        """Test that FileStorage has a docstring."""
        self.assertIsNotNone(FileStorage.__doc__)

    def test_all_docstring(self):
        """Test that all() has a docstring."""
        self.assertIsNotNone(FileStorage.all.__doc__)

    def test_new_docstring(self):
        """Test that new() has a docstring."""
        self.assertIsNotNone(FileStorage.new.__doc__)

    def test_save_docstring(self):
        """Test that save() has a docstring."""
        self.assertIsNotNone(FileStorage.save.__doc__)

    def test_reload_docstring(self):
        """Test that reload() has a docstring."""
        self.assertIsNotNone(FileStorage.reload.__doc__)


if __name__ == "__main__":
    unittest.main()

