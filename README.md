# Student Management System

A beginner-friendly web application built with **Flask**, **SQLAlchemy**, **WTForms**, and **Bootstrap 5** for managing student records. It lets you add, view, search, edit, and delete students, while displaying live summary statistics on a clean, responsive dashboard.

> **Note:** This project is a local development application. It does not include user authentication, role-based access control, or deployment configuration.

---

## Features

- **CRUD Operations**
  - **Create:** Add new student records (`Name`, `Age`, `Course`) via `/add_student`.
  - **Read:** View all registered students in a structured table via `/students`.
  - **Update:** Edit existing student details via `/edit_student/<id>`, pre-filled with the current record.
  - **Delete:** Remove student records using a `POST` request to `/delete_student/<id>`.
- **Search by Name or Course**
  - Case-insensitive partial search (`GET /students?search=...`) powered by SQLAlchemy `ilike` filtering across both `name` and `course`.
- **Dashboard & Statistics**
  - Displays **Total students**, **Courses** (unique course count), and **Average age**.
  - Lists the **Latest students** (up to 5 most recently added, ordered by highest ID first) and provides quick-action links.
  - Note: On the dashboard (`/`), statistics and latest students are fetched client-side from `/students`. On the `/students` page, the stat cards reflect the currently displayed (or filtered) records.
- **WTForms Validation**
  - Server-side validation using `StudentForm` (`FlaskForm`) with inline error messages and Bootstrap `is-invalid` field highlighting:
    - **Name:** Required, 2–100 characters.
    - **Age:** Required integer, range 1–120.
    - **Course:** Required, 2–100 characters.
- **Regex Validation**
  - **Name** (`^[A-Za-z ]+$`): Allows only letters and spaces.
  - **Course** (`^(?=.*[A-Za-z0-9])[A-Za-z0-9\s+#/&.-]+$`): Requires at least one letter or number and restricts characters to letters, numbers, spaces, `+`, `#`, `/`, `&`, `.`, and `-`.
- **CSRF Protection**
  - Enabled globally via `CSRFProtect(app)` from `Flask-WTF`.
  - Add/Edit forms include `{{ form.hidden_tag() }}`, and the Delete form includes a hidden `csrf_token` input.
- **Delete Confirmation**
  - Prompts the user with a browser confirmation dialog (`Are you sure you want to delete this student?`) before submitting a delete request.
- **Flash Notifications**
  - Dismissible Bootstrap alerts confirm when a student is added or updated.
- **Responsive Interface**
  - Collapsible offcanvas navigation drawer on mobile screens and a fixed sidebar on desktop.
  - Mobile-friendly table layout for student records on small viewports.

---

## Technology Stack

| Layer | Technology |
| :--- | :--- |
| **Backend** | Python, Flask (`3.1.3`) |
| **Database & ORM** | SQLite, Flask-SQLAlchemy (`3.1.1`) / SQLAlchemy (`2.1.10`) |
| **Forms & Security** | Flask-WTF (`1.3.0`), WTForms (`3.3.2`) |
| **Frontend** | HTML5, Jinja2 templates, Bootstrap `5.3.3` (CDN), Bootstrap Icons `1.11.3` (CDN) |
| **Styling** | Custom CSS (`static/style.css`) with Google Fonts (`Manrope`) |

*(Versions above reflect the current local virtual environment.)*

---

## Project Folder Structure

```text
StudentManagement/
├── app.py                  # Flask app configuration, SQLAlchemy model, and routes
├── forms.py                # WTForms StudentForm class and validation rules
├── requirements.txt        # Pinned project dependencies
├── instance/
│   └── students.db         # SQLite database (auto-created on startup)
├── static/
│   └── style.css           # Custom styling and responsive layout rules
├── templates/
│   ├── index.html          # Dashboard page (stats, latest students, quick actions)
│   ├── students.html       # Student list, search bar, stats, edit/delete actions
│   ├── add_student.html    # Form for creating a new student
│   └── edit_student.html   # Form for updating an existing student
└── venv/                   # Local Python virtual environment
```

---

## Installation

### Prerequisites

- **Python 3.x** installed on your system.
- **pip** (usually bundled with Python).

### 1. Navigate to the project folder

```bash
cd StudentManagement
```

### 2. Create and activate a Python virtual environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Dependency Installation

Install the project dependencies from `requirements.txt` inside your activated virtual environment:

```bash
pip install -r requirements.txt
```

> Transitive dependencies such as `Jinja2`, `Werkzeug`, `click`, `itsdangerous`, and `MarkupSafe` are installed automatically.

---

## Configuration & Running the Application

### Configuration Overview

All configuration is currently defined directly in `app.py`:

- **Database URI:** `sqlite:///students.db` — Flask-SQLAlchemy automatically stores the database at `instance/students.db` and creates the `student` table on startup via `db.create_all()`.
- **Secret Key:** `app.secret_key = 'student-management-secret'` — Required for Flask sessions, flash messages, and CSRF protection.
  > **Security note:** Replace the hardcoded secret key with an environment variable before running the app in any shared or production environment.
- **Debug Mode:** `app.run(debug=True)` is enabled by default for local development.

### Run the App

With your virtual environment activated and inside the `StudentManagement/` directory:

```bash
python app.py
```

Open your browser and go to:

```text
http://127.0.0.1:5000
```

### Available Routes

| Route | Method(s) | Description |
| :--- | :--- | :--- |
| `/` | `GET` | Dashboard with overview statistics and latest students |
| `/students` | `GET` | Full student list with optional `?search=<query>` filter |
| `/add_student` | `GET`, `POST` | Add a new student record |
| `/edit_student/<int:student_id>` | `GET`, `POST` | Edit an existing student record |
| `/delete_student/<int:student_id>` | `POST` | Delete a student record |

---

## Screenshots

No screenshots are included in the repository yet. Once captured, save them in a folder such as `screenshots/` and update the links below:

- **Dashboard:** `![Dashboard Screenshot](screenshots/dashboard.png)` *(placeholder)*
- **Students List & Search:** `![Students List Screenshot](screenshots/students.png)` *(placeholder)*
- **Add Student Form:** `![Add Student Screenshot](screenshots/add_student.png)` *(placeholder)*
- **Edit Student Form:** `![Edit Student Screenshot](screenshots/edit_student.png)` *(placeholder)*

---

## Future Improvements

Potential enhancements to consider as the project grows:

- Load `SECRET_KEY` and `SQLALCHEMY_DATABASE_URI` from environment variables (e.g., using a `.env` file).
- Move dashboard statistics and latest-student queries into the `/` Flask route instead of fetching `/students` on the client side.
- Add flash feedback messages after deleting a student record and a clear-search button.
- Extract the shared sidebar and page layout into a base Jinja2 template (`base.html`).
- Implement pagination and column sorting for larger student lists.
- Replace the browser `confirm()` dialog with a custom Bootstrap modal.
- Add automated unit and route tests (e.g., with `pytest`).
- Add user authentication and role-based access control if multi-user support is needed.
