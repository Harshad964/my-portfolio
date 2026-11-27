# ALFIDO TECH INTERNSHIP - TASK 4 SUBMISSION REPORT
## Topic: Full-Stack Web Application with Flask, SQLite, and Bootstrap 5

---

### 👨‍💻 Student Information
- **Student Name:** Harshad Shashikant Ayatode
- **College:** SVERI's College of Engineering, Pandharpur
- **Degree:** B.Tech in Computer Science & Engineering (Class of 2027)
- **Role:** Python / Software Developer Intern
- **GitHub Profile:** [https://github.com/Harshad964](https://github.com/Harshad964)
- **Task GitHub Repository Link:** [https://github.com/Harshad964/my-portfolio/tree/main/flask-crud-webapp](https://github.com/Harshad964/my-portfolio/tree/main/flask-crud-webapp)
- **Hosted Live Demo Link:** [https://harshad964.github.io/my-portfolio/](https://harshad964.github.io/my-portfolio/)

---

### 1. Objective & Requirements
- Build a complete web application to demonstrate backend engineering fundamentals.
- Implement modular Flask routing and dynamic Jinja2 template inheritance.
- Handle forms with GET and POST requests, including server-side validation and flash notifications.
- Execute full CRUD operations (Create, Read, Update, Delete) with persistent storage (SQLite database).
- Deliver a modern, responsive user interface using Bootstrap 5.

---

### 2. Architecture & Implementation Highlights
1. **Model-View-Controller (MVC) Pattern:**
   - **Model:** SQLite database (`taskflow.db`) handling relational task schemas.
   - **View:** Modular Jinja2 templates (`base.html`, `index.html`, `create.html`, `edit.html`).
   - **Controller:** Flask route endpoints handling HTTP GET & POST requests.
2. **Full CRUD Operations:**
   - **Create:** Adds tasks with priority levels, categories, and timestamps.
   - **Read:** Lists tasks with dynamic search bar and status dropdown filters.
   - **Update:** Pre-fills existing task data into an edit form for inline updating.
   - **Delete:** Protected POST deletion preventing accidental deletion via GET requests.
3. **UI/UX Design:** Dark-themed modern dashboard featuring live KPI counters, glassmorphic cards, and Bootstrap icons.

---

### 3. Core Source Code Snippet (`app.py`)

```python
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.config['SECRET_KEY'] = 'harshad-secret-key-taskflow-2026'

def get_db_connection():
    conn = sqlite3.connect('taskflow.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    tasks = conn.execute('SELECT * FROM tasks ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('index.html', tasks=tasks)

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        title = request.form['title'].strip()
        description = request.form.get('description', '').strip()
        if not title:
            flash('Task title is required!', 'danger')
            return render_template('create.html')

        conn = get_db_connection()
        conn.execute('INSERT INTO tasks (title, description) VALUES (?, ?)', (title, description))
        conn.commit()
        conn.close()
        flash('Task created successfully!', 'success')
        return redirect(url_for('index'))
    return render_template('create.html')
```

---

### 4. Verified Execution Output & Endpoints

```text
======================================================================
  TaskFlow Flask Web App is running!
  Access live local server at: http://127.0.0.1:5000
======================================================================

* Serving Flask app 'app'
* Debug mode: on
* Running on http://127.0.0.1:5000 (Press CTRL+C to quit)

--- [Verified Test Client Operations] ---
[TEST 1] GET /              -> Status 200 OK (Dashboard & Metrics Loaded)
[TEST 2] POST /create       -> Status 200 OK (Task Created & Flash Message Rendered)
[TEST 3] GET /toggle-status -> Status 302 Found (Status Toggled Pending <-> Completed)
[TEST 4] POST /delete/1     -> Status 302 Found (Record Deleted from SQLite)
```

---

### 5. Task Submission Links
- **Task GitHub URL:** [https://github.com/Harshad964/my-portfolio/tree/main/flask-crud-webapp](https://github.com/Harshad964/my-portfolio/tree/main/flask-crud-webapp)
- **Direct Application Code:** [https://github.com/Harshad964/my-portfolio/blob/main/flask-crud-webapp/app.py](https://github.com/Harshad964/my-portfolio/blob/main/flask-crud-webapp/app.py)
- **Hosted Portfolio / Demo:** [https://harshad964.github.io/my-portfolio/](https://harshad964.github.io/my-portfolio/)
