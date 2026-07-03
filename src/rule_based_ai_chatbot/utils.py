"""Utility functions for the Rule-Based AI Chatbot."""

from __future__ import annotations

import random
from datetime import datetime


def normalize_input(user_input: str) -> str:
    """Normalize user input for consistent matching."""
    return user_input.strip().lower()


def get_random_response(responses: list[str]) -> str:
    """Return a random response from the provided list."""
    return random.choice(responses)


def get_current_date() -> str:
    """Return the current date."""
    return datetime.now().strftime("%d %B %Y")


def get_current_time() -> str:
    """Return the current time."""
    return datetime.now().strftime("%I:%M %p")
