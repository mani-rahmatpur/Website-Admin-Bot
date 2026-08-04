<div align="center">

# ☁️ Cloud Espyr Management Bot

A Telegram-based administration bot built with **Python** and **Aiogram 3.x** for managing Cloud Espyr website content directly from Telegram.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python)
![Aiogram](https://img.shields.io/badge/Aiogram-3.x-2CA5E0?style=flat-square)
![Architecture](https://img.shields.io/badge/Architecture-Layered-success?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

</div>

---

## 📌 Overview

Cloud Espyr Management Bot is an administrative Telegram bot designed to manage website data safely and efficiently.

Instead of manually editing configuration files, administrators can manage website information directly through Telegram using a secure and structured interface.

The project follows a **Layered Architecture** that separates Telegram interaction, business logic, and data storage, making the codebase clean, maintainable, and easy to extend.

---

# ✨ Features

- 🔐 Authentication System
- 👤 Role-Based Access Control (Admin / Super Admin)
- 💰 Hosting Price Management
- 🌍 Domain Price Management
- 🏠 Homepage Content Management
- 💾 Automatic Backup Creation
- ♻ Backup Restore
- 📋 JSON-Based Storage
- 🔄 FSM (Finite State Machine) Workflows
- 📚 Fully Documented Source Code

---

# 🏗 Architecture

```
Telegram
    │
    ▼
Handlers
    │
    ▼
FSM
    │
    ▼
Core (Business Logic)
    │
    ▼
JSON Storage
```

Each layer has a single responsibility.

Business logic is completely isolated from Telegram handlers.

---

# 📂 Project Structure

```
project/
│
├── backups/              # Backup files
├── core/                 # Business logic
├── data/                 # JSON data files
├── handlers/             # Telegram handlers
├── keyboards/            # Telegram keyboards
├── logs/                 # Log files
├── states/               # FSM states
│
├── config.py
├── main.py
├── requirements.txt
└── README.md
```

---

# ⚙ Technologies

- Python 3.11+
- Aiogram 3.x
- Asyncio
- FSM
- JSON Storage
- Git

---

# 🚀 Getting Started

## Clone Repository

```bash
git clone https://github.com/<username>/<repository>.git
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Bot

```bash
python main.py
```

---

# 🔐 Permission Levels

## Admin

Can manage:

- Hosting prices
- Domain prices
- Backup system

---

## Super Admin

Has all Admin permissions plus:

- Homepage management
- Administrator management

---

# 💾 Backup System

The bot automatically creates a backup before any important modification.

Supported operations:

- Create Backup
- View Backup List
- Restore Backup

---

# 📜 Development Principles

The project follows these rules:

- Separation of Concerns
- Clean Architecture
- Single Responsibility Principle
- Fully Documented Code
- Business Logic inside `core`
- No direct JSON modification inside handlers

Correct flow:

```
Handler
    ↓
Core
    ↓
JSON
```

---

# 🧪 Testing

Before every release verify:

- Authentication
- Hosting Price Management
- Domain Management
- Homepage Management
- Backup Creation
- Backup Restore
- Navigation Buttons
- JSON Integrity

---

# 📚 Documentation

The entire project is documented.

Documentation includes:

- Modules
- Classes
- Functions
- Parameters
- Return Values

This makes onboarding new developers significantly easier.

---

# 🛣 Roadmap

Future improvements may include:

- SQLite support
- PostgreSQL support
- REST API
- Web Dashboard
- Scheduled Backups
- Notification System
- Multi-language Support

---

# 🤝 Contributing

Contributions are welcome.

When contributing:

- Follow the existing project architecture.
- Keep business logic inside the `core` package.
- Document every new module and function.
- Avoid duplicated code.

---

# 📄 License

This project is licensed under the **MIT License**.

---

# 👨‍💻 Author

Developed for **Cloud Espyr**

Built with ❤️ using Python and Aiogram.
