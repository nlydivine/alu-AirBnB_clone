#!/usr/bin/python3
"""This module defines the User class which inherits from BaseModel."""
from models.base_model import BaseModel


class User(BaseModel):
    """Represents a user with email, password, and name attributes."""

    email = ""
    password = ""
    first_name = ""
    last_name = ""

