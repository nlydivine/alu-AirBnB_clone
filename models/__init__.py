#!/usr/bin/python3
"""This module initializes the models package and creates a unique
FileStorage instance used across the entire application."""
from models.engine.file_storage import FileStorage


storage = FileStorage()
storage.reload()
