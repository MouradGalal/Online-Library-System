# Online Library System

This is a full-stack web application for an online library booking system, built with Python and the Flask framework.

## Features

*   User registration and authentication.
*   A public catalog of all available books with search functionality.
*   Users can borrow available books.
*   Users can return borrowed books.
*   A personal dashboard for users to view their currently borrowed books.
*   An admin interface to add new books to the catalog.

## Tech Stack

*   **Backend:** Flask, Flask-SQLAlchemy, Flask-Login
*   **Database:** SQLite
*   **Frontend:** Jinja2, Bootstrap 5
*   **Forms:** Flask-WTF

## Setup and Installation

Follow these steps to get the project running on your local machine.

### 1. Clone the Repository

```bash
git clone <your-github-repo-url>
cd online-library-system
```

### 2. Create and Activate a Virtual Environment

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

### 3. Install Dependencies

Install all the required packages from the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 4. Run the Application

Execute the `run.py` script to start the Flask development server.

```bash
flask run
```
Or
```bash
python run.py
```

The application will be available at `http://127.0.0.1:5000`.

### 5. First-Time Setup (Admin and Books)

When you run the application for the first time, it will automatically:
1.  Create the `library.db` database file.
2.  Create an **admin** user with the following credentials:
    -   **Username:** admin
    -   **Password:** password
3.  Populate the library with a few sample books.

You can log in as the admin to add more books to the catalog via the "Add Book" link in the navigation bar.

