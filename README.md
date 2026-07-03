# 🤖 Rule-Based AI Chatbot

A professional Rule-Based AI Chatbot built in Python as part of the **Decode Labs Artificial Intelligence Internship – Project 1**.

The chatbot uses rule-based logic (`if-else` and dictionary lookup) to simulate basic human conversation through predefined responses.

---

## 📌 Features

- 👋 Responds to greetings
- 💬 Answers predefined questions
- 📅 Shows the current date
- 🕒 Shows the current time
- ❓ Displays a help menu
- 🚪 Handles exit commands
- 🔁 Runs continuously until the user exits
- 🏗️ Modular project structure
- 📦 Built using modern Python packaging with **uv**

---

## 📂 Project Structure

```text
rule-based-ai-chatbot/
│
├── src/
│   └── rule_based_ai_chatbot/
│       ├── __init__.py
│       ├── __main__.py
│       ├── chatbot.py
│       ├── constants.py
│       ├── responses.py
│       └── utils.py
│
├── tests/
├── screenshots/
├── pyproject.toml
├── uv.lock
├── README.md
└── .gitignore
```

---

## 🚀 Getting Started

### Clone the repository

```bash
git clone https://github.com/hassan-javed321/rule-based-ai-chatbot.git
```

### Navigate to the project

```bash
cd rule-based-ai-chatbot
```

### Install dependencies

```bash
uv sync
```

### Run the chatbot

```bash
uv run chatbot
```

---

## 💻 Example

```text
====================================
🤖 Welcome to Rule-Based AI Chatbot
Type 'help' to see available commands.
Type 'exit' to quit.
====================================

You: hello
Bot: Hello! 👋

You: how are you
Bot: I'm doing great! Thanks for asking.

You: date
Bot: Today's date is 04 July 2026.

You: time
Bot: Current time is 10:30 PM.

You: exit
Bot: Goodbye! Have a great day.
```

---

## 🛠️ Technologies Used

- Python 3.14
- uv
- Ruff
- Rule-Based AI
- Command Line Interface (CLI)

---

## 📚 Concepts Covered

- Rule-Based Artificial Intelligence
- Decision Making using `if-else`
- Dictionary Lookup
- Functions
- Modular Programming
- Input Normalization
- Control Flow
- Python Packages

---

## 🎯 Project Objective

The goal of this project is to understand the fundamentals of Artificial Intelligence by building a simple rule-based chatbot that responds to predefined user inputs using logical decision-making.

---

## 👨‍💻 Author

**Hassan Javed**

AI Engineer

GitHub: https://github.com/hassan-javed321

---

## 📄 License

This project was developed for educational purposes as part of the Decode Labs AI Internship.