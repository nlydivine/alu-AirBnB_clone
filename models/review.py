#!/usr/bin/python3
"""This module defines the Review class which inherits from BaseModel."""
from models.base_model import BaseModel


class Review(BaseModel):
    """Represents a review for a place, written by a user."""

    place_id = ""
    user_id = ""
    text = ""

