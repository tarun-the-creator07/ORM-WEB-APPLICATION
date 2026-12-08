import os
from datetime import date, datetime

from flask import Flask, flash, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import or_

db = SQLAlchemy()


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, default="")
    due_date = db.Column(db.Date, nullable=True)
    priority = db.Column(db.String(10), nullable=False, default="Medium")
    status = db.Column(db.String(20), nullable=False, default="Pending")
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-change-this-secret")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
        "DATABASE_URL", "sqlite:///tasks.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.get("/")
    def index():
        search = request.args.get("q", "").strip()
        status_filter = request.args.get("status", "All")
        priority_filter = request.args.get("priority", "All")

        query = Task.query
        if search:
            pattern = f"%{search}%"
            query = query.filter(
                or_(Task.title.ilike(pattern), Task.description.ilike(pattern))
            )
        if status_filter in {"Pending", "In Progress", "Completed"}:
            query = query.filter_by(status=status_filter)
        if priority_filter in {"Low", "Medium", "High"}:
            query = query.filter_by(priority=priority_filter)

        tasks = query.order_by(
            Task.status == "Completed", Task.due_date.is_(None), Task.due_date,
            Task.created_at.desc()
        ).all()
        all_tasks = Task.query.all()
        stats = {
            "total": len(all_tasks),
            "pending": sum(t.status == "Pending" for t in all_tasks),
            "progress": sum(t.status == "In Progress" for t in all_tasks),
            "completed": sum(t.status == "Completed" for t in all_tasks),
        }
        return render_template(
            "index.html", tasks=tasks, stats=stats, search=search,
            status_filter=status_filter, priority_filter=priority_filter,
            today=date.today()
        )

    @app.post("/tasks")
    def create_task():
        title = request.form.get("title", "").strip()
        if not title:
            flash("Please enter a task title.", "error")
            return redirect(url_for("index"))
        if len(title) > 120:
            flash("Task titles must be 120 characters or fewer.", "error")
            return redirect(url_for("index"))

        due_value = request.form.get("due_date", "").strip()
        try:
            due_date = date.fromisoformat(due_value) if due_value else None
        except ValueError:
            due_date = None

        priority = request.form.get("priority", "Medium")
        if priority not in {"Low", "Medium", "High"}:
            priority = "Medium"

        task = Task(
            title=title,
            description=request.form.get("description", "").strip(),
            due_date=due_date,
            priority=priority,
        )
        db.session.add(task)
        db.session.commit()
        flash("Task created successfully.", "success")
        return redirect(url_for("index"))

    @app.post("/tasks/<int:task_id>/update")
    def update_task(task_id):
        task = db.get_or_404(Task, task_id)
        title = request.form.get("title", "").strip()
        if not title or len(title) > 120:
            flash("Enter a title between 1 and 120 characters.", "error")
            return redirect(url_for("index"))

        task.title = title
        task.description = request.form.get("description", "").strip()
        task.priority = request.form.get("priority", "Medium")
        if task.priority not in {"Low", "Medium", "High"}:
            task.priority = "Medium"
        due_value = request.form.get("due_date", "").strip()
        try:
            task.due_date = date.fromisoformat(due_value) if due_value else None
        except ValueError:
            task.due_date = None
        db.session.commit()
        flash("Task updated.", "success")
        return redirect(url_for("index"))

    @app.post("/tasks/<int:task_id>/status")
    def update_status(task_id):
        task = db.get_or_404(Task, task_id)
        status = request.form.get("status", "")
        if status in {"Pending", "In Progress", "Completed"}:
            task.status = status
            db.session.commit()
            flash("Task status updated.", "success")
        else:
            flash("Invalid task status.", "error")
        return redirect(url_for("index"))

    @app.post("/tasks/<int:task_id>/delete")
    def delete_task(task_id):
        task = db.get_or_404(Task, task_id)
        db.session.delete(task)
        db.session.commit()
        flash("Task deleted.", "success")
        return redirect(url_for("index"))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
