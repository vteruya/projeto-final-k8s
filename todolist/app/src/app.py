import os

from flask import Flask, flash, redirect, render_template, request, url_for
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text

db = SQLAlchemy()
migrate = Migrate()


class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(180), nullable=False)
    done = db.Column(db.Boolean, nullable=False, default=False)


def create_app():
    app = Flask(__name__, template_folder="../templates")
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "local-development-key")
    database_url = os.environ.get(
        "DATABASE_URL", "sqlite:///todolist.db"
    )
    if database_url.startswith("postgres://"):
        database_url = database_url.replace("postgres://", "postgresql+psycopg://", 1)
    elif database_url.startswith("postgresql://"):
        database_url = database_url.replace("postgresql://", "postgresql+psycopg://", 1)
    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    migrate.init_app(app, db)

    @app.get("/")
    def index():
        todos = Todo.query.order_by(Todo.id.desc()).all()
        return render_template("index.html", todos=todos)

    @app.post("/todos")
    def add_todo():
        title = request.form.get("title", "").strip()
        if not title:
            flash("Digite uma tarefa antes de adicionar.", "error")
        elif len(title) > 180:
            flash("A tarefa deve ter no máximo 180 caracteres.", "error")
        else:
            db.session.add(Todo(title=title))
            db.session.commit()
            flash("Tarefa adicionada.", "success")
        return redirect(url_for("index"))

    @app.post("/todos/<int:todo_id>/toggle")
    def toggle_todo(todo_id):
        todo = db.get_or_404(Todo, todo_id)
        todo.done = not todo.done
        db.session.commit()
        return redirect(url_for("index"))

    @app.post("/todos/<int:todo_id>/delete")
    def delete_todo(todo_id):
        todo = db.get_or_404(Todo, todo_id)
        db.session.delete(todo)
        db.session.commit()
        flash("Tarefa removida.", "success")
        return redirect(url_for("index"))

    @app.get("/health")
    def health():
        db.session.execute(text("SELECT 1"))
        return {"status": "ok"}, 200

    return app


app = create_app()
