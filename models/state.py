#!/usr/bin/python3
"""This module defines the State class which inherits from BaseModel."""
from models.base_model import BaseModel


class State(BaseModel):
    """Represents a state with a name attribute."""

    name = ""

