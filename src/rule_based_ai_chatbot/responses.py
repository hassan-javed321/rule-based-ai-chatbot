"""Chatbot response definitions."""

from typing import Final

RESPONSES: Final[dict[str, list[str]]] = {
    "hello": [
        "Hello! ",
        "Hi there!",
        "Hey! Nice to meet you.",
    ],
    "hi": [
        "Hi! ",
        "Hello!",
        "Hey there!",
    ],
    "hey": [
        "Hey! ",
        "Hello!",
        "Hi! How can I help you?",
    ],
    "how are you": [
        "I'm doing great! Thanks for asking.",
        "I'm fine. How about you?",
        "I'm always ready to help!",
    ],
    "what is your name": [
        "My name is Rule-Based AI Chatbot.",
        "I'm your Rule-Based AI Chatbot.",
    ],
    "who created you": [
        "I was created by Hassan Javed as part of a Decode Labs AI internship project.",
    ],
    "what can you do": [
        "I can answer simple predefined questions and have basic conversations.",
    ],
    "help": [
        (
            "Available commands:\n"
            "- hello\n"
            "- hi\n"
            "- hey\n"
            "- how are you\n"
            "- what is your name\n"
            "- who created you\n"
            "- what can you do\n"
            "- date\n"
            "- time\n"
            "- help\n"
            "- exit"
        ),
    ],
}
