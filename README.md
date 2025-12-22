# Favorites Manager (Python)

## Description
A console-based Favorites Manager written in Python. The program allows users to add, remove, update, and view a list of favorites. Favorites are stored persistently using a JSON file, so data is saved between program runs.

---

## Features
- Add items to a favorites list
- Remove items from the list
- Update existing favorites
- View all saved favorites
- Persistent storage using a JSON file
- Input validation and error handling
- Automatically creates the data file if it does not exist

---

## Tech Stack
- **Language:** Python
- **Libraries:** json, os
- **Concepts:** File handling, JSON persistence, lists, functions, input validation, loops

---

## Project Structure
- favorites.py – program logic and user interface
- favorites.json – stores the list of favorites (auto-generated)

---

## How to Run
1. Run the program in Python 3:
```bash
python favorites.py
```
2. Choose from the menu options:
- Add favorite
- Remove favorite
- Update favorite
- Show favorites
- Exit program

---

## Notes
- Favorites are saved in favorites.json in the same directory as the script.
- Data persists even after the program exits.
- Input is validated to prevent empty or invalid entries.
