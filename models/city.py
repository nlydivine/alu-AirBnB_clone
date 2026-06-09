#!/usr/bin/python3
"""This module defines the City class which inherits from BaseModel."""
from models.base_model import BaseModel


class City(BaseModel):
    """Represents a city with a state_id and name."""

    state_id = ""
    name = ""

