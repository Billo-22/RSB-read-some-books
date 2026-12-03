# RSB — Read Some Books

> **Status:** Work in Progress (Active Development)

A web application built with **Flask** to organize a personal collection of books, manga, comics, and reading lists, complete with user authentication and form validation.

## Tech Stack

* **Backend:** Python, Flask, Flask-WTF, WTForms (`email-validator`)
* **Frontend:** HTML5, CSS3, Bootstrap, Jinja2
* **Version Control:** Git & GitHub

## Current Features & Structure

- **Package & App Entry (`rsb/__init__.py`, `run.py`):** Application setup, database initialization (`SQLAlchemy` with `rsb.db`), session management via `Flask-Login` (`LoginManager`), and the entry point for running the app.
- **Database Models (`rsb/models.py`):** Relational schema defining `User`, `Book`, and `Category` models with category filtering support (`slug`) and user-book reading status tracking. `User` integrates with `Flask-Login` (`UserMixin` and a `user_loader`).
- **Authentication Forms (`rsb/forms.py`):** Registration and login forms with field validation, password strength rules, and duplicate username/email checks against the database.
- **Routing (`rsb/routes.py`):** Page routes and request handling, including working authentication flows:
  - `/register`: creates a user with a hashed password (`werkzeug.security`) and redirects to login.
  - `/login`: verifies credentials, starts a session with an optional "remember me", and shows success/failure flash messages.
  - `/logout`: ends the current session.
  - `/dashboard`: basic user dashboard page (currently displays the username).
  - Logged-in users are redirected away from the registration page.
- **Templates (`rsb/templates/`):** `layout.html` (navbar adapts to login state, with an account dropdown for Dashboard and Logout), `home.html`, `about.html`, `login.html`, `register.html`, and `dashboard.html`.
- **Static Assets (`rsb/static/`):** Custom styles (`main.css`) and visual assets/covers.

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