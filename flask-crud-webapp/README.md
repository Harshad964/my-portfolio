# TaskFlow - Full-Stack Flask CRUD Web Application

**Author:** Harshad Ayatode  
**Role:** Aspiring Software Developer  
**College:** SVERI's College of Engineering, Pandharpur  
**Tech Stack:** Python 3.14, Flask 3.1, SQLite3, Jinja2, Bootstrap 5, Bootstrap Icons  
**GitHub Repository:** [https://github.com/Harshad964/my-portfolio/tree/main/flask-crud-webapp](https://github.com/Harshad964/my-portfolio/tree/main/flask-crud-webapp)  

---

## 📌 Project Overview
**TaskFlow** is an end-to-end web application developed to demonstrate fundamental backend engineering concepts using **Python Flask**. The project implements modular HTTP routing, form submission handling (GET & POST), persistent relational data storage (SQLite), server-side input validation, and a sleek, dark-themed responsive user interface styled with **Bootstrap 5**.

---

## 🚀 Key Architectural Features

### 1. Flask Routing & Architecture
- **Root Dashboard (`/` - GET):** Renders the task dashboard with live KPI counters (Total, Completed, Pending) and query parameter search/filtering.
- **Task Creation (`/create` - GET & POST):** Serves the interactive form on GET and processes form submissions with input validation on POST.
- **Task Update (`/edit/<id>` - GET & POST):** Pre-populates the existing task data and commits updates.
- **Status Toggle (`/toggle-status/<id>` - GET):** One-click toggle between `Pending` and `Completed`.
- **Task Deletion (`/delete/<id>` - POST):** Safe resource deletion via HTTP POST with JavaScript confirmation modals.

### 2. Jinja2 Templating & Layout Inheritance
- `base.html`: Common layout wrapper containing modern sticky navigation, responsive meta tags, Bootstrap 5 CDN, and flash notification containers.
- `index.html`, `create.html`, `edit.html`: Child templates extending `base.html` with dedicated blocks.

### 3. Persistent Data Storage (SQLite3)
- Fully relational SQLite database (`taskflow.db`) automatically initialized on startup with `CREATE TABLE IF NOT EXISTS`.
- `sqlite3.Row` factory enabled for dictionary-like column access in Jinja2 templates.

### 4. Modern UI & UX (Bootstrap 5 Dark Mode)
- **Glassmorphic Cards:** Styled with deep slate navy (`#080d1a`, `#0f192f`) and cyan accents (`#38bdf8`).
- **Dynamic Badges:** Color-coded priority badges (`High` = Red, `Medium` = Yellow, `Low` = Blue).
- **Flash Alerts:** Real-time feedback banners for user actions (`success`, `warning`, `danger`, `info`).

---

## 📂 Project Structure

```
flask-crud-webapp/
├── app.py                     # Main Flask backend application & routing logic
├── taskflow.db                # SQLite database (auto-generated)
├── README.md                  # Project overview and run guide
├── DOCUMENTATION.md           # In-depth technical report & architecture
└── templates/                 # Jinja2 HTML templates
    ├── base.html              # Base layout with navbar & Bootstrap 5
    ├── index.html             # Dashboard with task list, filters & metrics
    ├── create.html            # Task creation form
    └── edit.html              # Task editing form
```

---

## 💻 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Harshad964/my-portfolio.git
   cd my-portfolio/flask-crud-webapp
   ```

2. **Install dependencies:**
   ```bash
   pip install flask
   ```

3. **Start the Flask development server:**
   ```bash
   python app.py
   ```

4. **Access the Web Application:**
   Open your browser and navigate to:
   👉 **`http://127.0.0.1:5000`**

---

## 📸 Workflow & CRUD Operations

| Operation | HTTP Method | Route | Description |
| :--- | :--- | :--- | :--- |
| **Create** | `POST` | `/create` | Validates title, inserts new task record into SQLite, redirects with flash message. |
| **Read** | `GET` | `/` | Retrieves and displays task records with optional keyword and status filters. |
| **Update** | `POST` | `/edit/<id>` | Modifies task fields (title, description, priority, category, status). |
| **Delete** | `POST` | `/delete/<id>` | Removes record permanently from SQLite database. |
| **Toggle** | `GET` | `/toggle-status/<id>` | Quick toggle between Pending and Completed. |

---

## 📜 License
This project is open-source and free to use for educational and interview evaluation purposes.
