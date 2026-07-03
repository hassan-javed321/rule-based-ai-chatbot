"""Application constants."""

from typing import Final

APP_NAME: Final = "Rule-Based AI Chatbot"

BOT_NAME: Final = "ChatBot"

WELCOME_MESSAGE: Final = f"""
====================================
🤖 Welcome to {APP_NAME}
Type 'help' to see available commands.
Type 'exit' to quit.
====================================
"""

GOODBYE_MESSAGE: Final = "👋 Goodbye! Have a great day."

DEFAULT_RESPONSE: Final = (
    "🤔 Sorry, I don't understand that.\nType 'help' to see available commands."
)

EXIT_COMMANDS: Final = {
    "exit",
    "quit",
    "bye",
}

HELP_MESSAGE: Final = """
Available Commands
------------------
hello
hi
hey

how are you

what is your name

what can you do

time

date

help

exit
"""
