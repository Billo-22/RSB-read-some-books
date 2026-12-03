# RSB — Read Some Books

> **Status:** Work in Progress (Active Development)

A web application built with **Flask** to organize a personal collection of books, manga, comics, and reading lists, complete with user authentication and form validation.

## Tech Stack

* **Backend:** Python, Flask, Flask-SQLAlchemy (SQLite), Flask-Login, Flask-WTF, WTForms (`email-validator`), Werkzeug (password hashing)
* **Frontend:** HTML5, CSS3, Bootstrap 5, Jinja2
* **Version Control:** Git & GitHub

## Current Features & Structure

- **Package & App Entry (`rsb/__init__.py`, `run.py`):** Application setup, database initialization (`SQLAlchemy` with `rsb.db`), session management via `Flask-Login` (`LoginManager`, with a login redirect and an info message for pages that require login), and the entry point for running the app.
- **Database Models (`rsb/models.py`):** Relational schema defining `User`, `Book`, and `Category` models with category filtering support (`slug`) and user-book reading status tracking. `User` integrates with `Flask-Login` (`UserMixin` and a `user_loader`).
- **Forms (`rsb/forms.py`):** Registration and login forms with field validation, password strength rules, and duplicate username/email checks against the database. `UpdateProfileForm` lets a logged-in user change their username and email, skipping the duplicate check when the value is unchanged.
- **Routing (`rsb/routes.py`):** Page routes and request handling, including working authentication and account flows:
  - `/register`: creates a user with a hashed password (`werkzeug.security`) and redirects to login.
  - `/login`: verifies credentials, starts a session with an optional "remember me", shows success/failure flash messages, and redirects back to the originally requested page (`next`).
  - `/logout`: ends the current session.
  - `/dashboard`: protected page (`@login_required`) with a profile form to update username and email, pre-filled with the current values.
  - Logged-in users are redirected away from the registration page.
- **Templates (`rsb/templates/`):** `layout.html` (navbar adapts to login state, with an account dropdown for Dashboard and Logout), `home.html`, `about.html`, `login.html`, `register.html`, and `dashboard.html` (Bootstrap tabs, currently a Profile tab showing the user's name and the update form).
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
   pip install flask flask-wtf wtforms email-validator flask-login flask-sqlalchemy
   ```

4. **Run the application:**
   ```bash
   python run.py
   ```

## Roadmap / Upcoming Additions

* [x] Database integration and user session handling
* [ ] Adding, editing, and filtering books by category and reading status
* [ ] UI polish and screenshots once core flows are complete

## Author

Developed by **Belal Mohammad Masood** (`Billo-22`).