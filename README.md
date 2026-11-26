# RSB — Read Some Books

> **Status:** Work in Progress (Active Development)

A web application built with **Flask** to organize a personal collection of books, manga, comics, and reading lists, complete with user authentication and form validation.

## Tech Stack

* **Backend:** Python, Flask, Flask-WTF, WTForms (`email-validator`)
* **Frontend:** HTML5, CSS3, Bootstrap, Jinja2
* **Version Control:** Git & GitHub

## Current Features & Structure

* **Authentication Forms (`forms.py`):** Registration and login forms with field validation and password strength rules.
* **Routing & App Entry (`app.py`, `routers.py`):** Page routes and application setup.
* **Templates (`templates/`):** `layout.html`, `home.html`, `about.html`, `login.html`, and `register.html`.
* **Static Assets (`static/`):** Custom styles (`main.css`) and visual assets/covers.

## Getting Started Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Billo-22/RSB-read-some-books.git](https://github.com/Billo-22/RSB-read-some-books.git)
   cd RSB-read-some-books
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv flaskvenv
   # On Windows (Git Bash):
   source flaskvenv/Scripts/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install flask flask-wtf wtforms email-validator
   ```

4. **Run the application:**
   ```bash
   python app.py
   ```

## Roadmap / Upcoming Additions

* [ ] Database integration and user session handling
* [ ] Adding, editing, and filtering books by category and reading status
* [ ] UI polish and screenshots once core flows are complete

## Author

Developed by **Belal Mohammad Masood** (`Billo-22`).