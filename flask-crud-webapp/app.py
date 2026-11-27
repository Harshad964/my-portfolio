"""
================================================================================
Title: TaskFlow - Flask Web Application with Full CRUD Architecture
Author: Harshad Ayatode
Description:
    Demonstrates:
    1. Flask Routing (GET & POST)
    2. Jinja2 Dynamic Templating & Template Inheritance (base.html)
    3. Form Handling with Server-side Validation & Flash Messages
    4. SQLite Database Persistence with CRUD (Create, Read, Update, Delete)
    5. Clean, Modern UI using Bootstrap 5 & Bootstrap Icons
================================================================================
"""

import os
import sqlite3
from datetime import datetime
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    abort
)

app = Flask(__name__)
# Secret key for session security & flash notifications
app.config['SECRET_KEY'] = 'harshad-secret-key-taskflow-2026'

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, 'taskflow.db')


# ==============================================================================
# DATABASE INITIALIZATION & HELPER FUNCTIONS
# ==============================================================================

def get_db_connection():
    """
    Creates and returns a connection to the SQLite database.
    Sets row_factory to sqlite3.Row for dictionary-like column access.
    """
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """
    Initializes database schema and populates starter tasks if empty.
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    # Create tasks table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT DEFAULT 'Medium',
            category TEXT DEFAULT 'Development',
            status TEXT DEFAULT 'Pending',
            created_at TEXT NOT NULL
        )
    ''')

    # Seed initial sample data if table is currently empty
    cursor.execute('SELECT COUNT(*) FROM tasks')
    if cursor.fetchone()[0] == 0:
        sample_tasks = [
            (
                "Build RESTful Backend with Flask",
                "Implement modular blueprint routes, database models, and error handlers.",
                "High",
                "Development",
                "Completed",
                datetime.now().strftime("%Y-%m-%d %H:%M")
            ),
            (
                "Design Responsive Bootstrap 5 Interface",
                "Create modern card components, clean navigation, and accessible forms.",
                "Medium",
                "UI/UX",
                "In Progress",
                datetime.now().strftime("%Y-%m-%d %H:%M")
            ),
            (
                "Integrate Machine Learning Sentiment Pipeline",
                "Connect Hugging Face transformer model to classify customer feedback.",
                "High",
                "AI / ML",
                "Pending",
                datetime.now().strftime("%Y-%m-%d %H:%M")
            )
        ]
        cursor.executemany('''
            INSERT INTO tasks (title, description, priority, category, status, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', sample_tasks)

    conn.commit()
    conn.close()


# ==============================================================================
# FLASK ROUTES (CRUD OPERATIONS)
# ==============================================================================

@app.route('/')
def index():
    """
    READ (List all tasks):
    Fetches tasks with optional search filtering by keyword or status.
    """
    search_query = request.args.get('search', '').strip()
    status_filter = request.args.get('status', '').strip()

    conn = get_db_connection()
    cursor = conn.cursor()

    query = 'SELECT * FROM tasks WHERE 1=1'
    params = []

    if search_query:
        query += ' AND (title LIKE ? OR description LIKE ?)'
        params.extend([f'%{search_query}%', f'%{search_query}%'])

    if status_filter:
        query += ' AND status = ?'
        params.append(status_filter)

    query += ' ORDER BY id DESC'
    cursor.execute(query, params)
    tasks = cursor.fetchall()

    # Calculate summary metrics for dashboard cards
    cursor.execute('SELECT COUNT(*) FROM tasks')
    total_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status = 'Completed'")
    completed_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status = 'Pending'")
    pending_count = cursor.fetchone()[0]

    conn.close()

    return render_template(
        'index.html',
        tasks=tasks,
        total_count=total_count,
        completed_count=completed_count,
        pending_count=pending_count,
        search_query=search_query,
        status_filter=status_filter
    )


@app.route('/create', methods=['GET', 'POST'])
def create():
    """
    CREATE (Add new task):
    GET: Displays clean Bootstrap task creation form.
    POST: Validates form input, inserts record into SQLite, and flashes message.
    """
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        priority = request.form.get('priority', 'Medium')
        category = request.form.get('category', 'General')
        status = request.form.get('status', 'Pending')

        # Form Validation
        if not title:
            flash('Task title is required!', 'danger')
            return render_template('create.html')

        created_at = datetime.now().strftime("%Y-%m-%d %H:%M")

        conn = get_db_connection()
        conn.execute('''
            INSERT INTO tasks (title, description, priority, category, status, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (title, description, priority, category, status, created_at))
        conn.commit()
        conn.close()

        flash(f"Task '{title}' created successfully!", 'success')
        return redirect(url_for('index'))

    return render_template('create.html')


@app.route('/edit/<int:task_id>', methods=['GET', 'POST'])
def edit(task_id):
    """
    UPDATE (Modify existing task):
    GET: Loads existing task data into pre-filled form.
    POST: Commits edited fields to database.
    """
    conn = get_db_connection()
    task = conn.execute('SELECT * FROM tasks WHERE id = ?', (task_id,)).fetchone()

    if task is None:
        conn.close()
        abort(404)

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        priority = request.form.get('priority', 'Medium')
        category = request.form.get('category', 'General')
        status = request.form.get('status', 'Pending')

        if not title:
            flash('Task title cannot be empty!', 'danger')
            return render_template('edit.html', task=task)

        conn.execute('''
            UPDATE tasks
            SET title = ?, description = ?, priority = ?, category = ?, status = ?
            WHERE id = ?
        ''', (title, description, priority, category, status, task_id))
        conn.commit()
        conn.close()

        flash(f"Task #{task_id} updated successfully!", 'info')
        return redirect(url_for('index'))

    conn.close()
    return render_template('edit.html', task=task)


@app.route('/toggle-status/<int:task_id>')
def toggle_status(task_id):
    """
    Quick status toggle (Pending <-> Completed).
    """
    conn = get_db_connection()
    task = conn.execute('SELECT status FROM tasks WHERE id = ?', (task_id,)).fetchone()

    if task:
        new_status = 'Pending' if task['status'] == 'Completed' else 'Completed'
        conn.execute('UPDATE tasks SET status = ? WHERE id = ?', (new_status, task_id))
        conn.commit()
        flash(f"Task status changed to {new_status}!", 'secondary')

    conn.close()
    return redirect(url_for('index'))


@app.route('/delete/<int:task_id>', methods=['POST'])
def delete(task_id):
    """
    DELETE (Remove task):
    Safely executes deletion via POST request to prevent accidental GET clicks.
    """
    conn = get_db_connection()
    conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()

    flash(f'Task #{task_id} was deleted successfully.', 'warning')
    return redirect(url_for('index'))


# ==============================================================================
# APP ENTRY POINT
# ==============================================================================

if __name__ == '__main__':
    # Initialize the database on startup
    init_db()
    print("=" * 70)
    print("  TaskFlow Flask Web App is running!")
    print("  Access live local server at: http://127.0.0.1:5000")
    print("=" * 70)
    app.run(debug=True, port=5000)
