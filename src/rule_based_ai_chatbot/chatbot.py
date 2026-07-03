"""Main chatbot application."""

from __future__ import annotations

from .constants import (
    DEFAULT_RESPONSE,
    EXIT_COMMANDS,
    GOODBYE_MESSAGE,
    WELCOME_MESSAGE,
)
from .responses import RESPONSES
from .utils import (
    get_current_date,
    get_current_time,
    get_random_response,
    normalize_input,
)


def process_command(command: str) -> str:
    """
    Process the user's command and return the appropriate response.
    """

    if command == "date":
        return f"📅 Today's date is {get_current_date()}."

    if command == "time":
        return f"🕒 Current time is {get_current_time()}."

    if command in RESPONSES:
        return get_random_response(RESPONSES[command])

    return DEFAULT_RESPONSE


def start_chat() -> None:
    """
    Start the chatbot conversation.
    """

    print(WELCOME_MESSAGE)

    while True:
        user_input = input("You: ")

        command = normalize_input(user_input)

        if command in EXIT_COMMANDS:
            print(f"Bot: {GOODBYE_MESSAGE}")
            break

        response = process_command(command)

        print(f"Bot: {response}")


def main() -> None:
    """
    Application entry point.
    """

    start_chat()


if __name__ == "__main__":
    main()
