#!/usr/bin/python3
"""This module defines the Amenity class which inherits from BaseModel."""
from models.base_model import BaseModel


class Amenity(BaseModel):
    """Represents an amenity with a name attribute."""

    name = ""

