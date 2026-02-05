# Shop Payment & Installment Management System

## Overview
A desktop-based offline application for mobile shop owners to manage customer records, device sales, installment payments, cash transactions, profits, and investments. Built with Python, Tkinter, and SQLite.

## Features
- PIN-based login system for security
- Add, view, update, search, and delete customers
- Installment management with automatic calculations
- Installment reminder system
- Structured data entry with validation
- Dark/Light mode toggle
- Single-frame dashboard layout
- Local offline storage (SQLite)
- Record management (search, delete)
- Can be packaged as standalone `.exe` (PyInstaller)

## Technologies Used
| Component            | Technology       |
| -------------------- | --------------- |
| Programming Language | Python           |
| GUI Framework        | Tkinter          |
| Database             | SQLite           |
| Authentication       | PIN-based system |
| Packaging            | PyInstaller      |

## Getting Started
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `python app/main.py`

## Packaging
To create a standalone executable:
```
pyinstaller --onefile --noconsole app/main.py
```

## License
MIT