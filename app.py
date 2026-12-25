import os
import sqlite3
from datetime import datetime
from flask import Flask, flash, redirect, render_template, request, url_for, abort

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE = os.environ.get("DATABASE_PATH", os.path.join(BASE_DIR, "instance", "projects.db"))

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-secret-key")


def get_db():
    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT DEFAULT '',
                status TEXT NOT NULL DEFAULT 'Planning',
                created_at TEXT NOT NULL
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                is_done INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL,
                FOREIGN KEY(project_id) REFERENCES projects(id) ON DELETE CASCADE
            )
        """)
        db.execute("PRAGMA foreign_keys = ON")


def project_or_404(project_id):
    with get_db() as db:
        project = db.execute("SELECT * FROM projects WHERE id = ?", (project_id,)).fetchone()
    if project is None:
        abort(404)
    return project


@app.route("/")
def index():
    with get_db() as db:
        projects = db.execute("""
            SELECT p.*,
                   COUNT(t.id) AS task_count,
                   COALESCE(SUM(t.is_done), 0) AS completed_count
            FROM projects p
            LEFT JOIN tasks t ON t.project_id = p.id
            GROUP BY p.id
            ORDER BY p.created_at DESC
        """).fetchall()
        totals = db.execute("""
            SELECT COUNT(*) AS projects,
                   (SELECT COUNT(*) FROM tasks) AS tasks,
                   (SELECT COALESCE(SUM(is_done), 0) FROM tasks) AS completed
            FROM projects
        """).fetchone()
    return render_template("index.html", projects=projects, totals=totals)


@app.route("/projects/new", methods=["GET", "POST"])
def new_project():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        description = request.form.get("description", "").strip()
        status = request.form.get("status", "Planning")
        if not name:
            flash("Project name is required.", "error")
            return render_template("project_form.html", project=None)
        if status not in {"Planning", "In progress", "Completed"}:
            status = "Planning"
        with get_db() as db:
            db.execute(
                "INSERT INTO projects (name, description, status, created_at) VALUES (?, ?, ?, ?)",
                (name, description, status, datetime.now().isoformat(timespec="seconds"))
            )
        flash("Project created successfully.", "success")
        return redirect(url_for("index"))
    return render_template("project_form.html", project=None)


@app.route("/projects/<int:project_id>")
def project_detail(project_id):
    project = project_or_404(project_id)
    with get_db() as db:
        tasks = db.execute(
            "SELECT * FROM tasks WHERE project_id = ? ORDER BY created_at DESC, id DESC",
            (project_id,)
        ).fetchall()
    total = len(tasks)
    completed = sum(task["is_done"] for task in tasks)
    progress = round(completed / total * 100) if total else 0
    return render_template("project_detail.html", project=project, tasks=tasks,
                           total=total, completed=completed, progress=progress)


@app.route("/projects/<int:project_id>/edit", methods=["GET", "POST"])
def edit_project(project_id):
    project = project_or_404(project_id)
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        description = request.form.get("description", "").strip()
        status = request.form.get("status", "Planning")
        if not name:
            flash("Project name is required.", "error")
            return render_template("project_form.html", project=project)
        if status not in {"Planning", "In progress", "Completed"}:
            status = "Planning"
        with get_db() as db:
            db.execute(
                "UPDATE projects SET name = ?, description = ?, status = ? WHERE id = ?",
                (name, description, status, project_id)
            )
        flash("Project updated.", "success")
        return redirect(url_for("project_detail", project_id=project_id))
    return render_template("project_form.html", project=project)


@app.post("/projects/<int:project_id>/delete")
def delete_project(project_id):
    project_or_404(project_id)
    with get_db() as db:
        db.execute("PRAGMA foreign_keys = ON")
        db.execute("DELETE FROM tasks WHERE project_id = ?", (project_id,))
        db.execute("DELETE FROM projects WHERE id = ?", (project_id,))
    flash("Project deleted.", "success")
    return redirect(url_for("index"))


@app.post("/projects/<int:project_id>/tasks")
def add_task(project_id):
    project_or_404(project_id)
    title = request.form.get("title", "").strip()
    if not title:
        flash("Task title cannot be empty.", "error")
    else:
        with get_db() as db:
            db.execute(
                "INSERT INTO tasks (project_id, title, created_at) VALUES (?, ?, ?)",
                (project_id, title, datetime.now().isoformat(timespec="seconds"))
            )
        flash("Task added.", "success")
    return redirect(url_for("project_detail", project_id=project_id))


@app.post("/tasks/<int:task_id>/toggle")
def toggle_task(task_id):
    with get_db() as db:
        task = db.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
        if task is None:
            abort(404)
        db.execute("UPDATE tasks SET is_done = ? WHERE id = ?",
                   (0 if task["is_done"] else 1, task_id))
        project_id = task["project_id"]
    return redirect(url_for("project_detail", project_id=project_id))


@app.post("/tasks/<int:task_id>/delete")
def delete_task(task_id):
    with get_db() as db:
        task = db.execute("SELECT project_id FROM tasks WHERE id = ?", (task_id,)).fetchone()
        if task is None:
            abort(404)
        project_id = task["project_id"]
        db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    flash("Task deleted.", "success")
    return redirect(url_for("project_detail", project_id=project_id))


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    init_db()
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
