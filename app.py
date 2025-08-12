from flask import Flask, render_template, request, redirect, url_for 
from flask_migrate import Migrate 
from models.tarefa_model import db, Tarefa

migrate = Migrate()

def create_app():
    app = Flask(__name__)

    # Config do banco: SQLite local. Troque por PostgreSQL quando quiser.
    # Ex.: postgresql+psycopg2://usuario:senha@localhost:5432/lista_tarefas
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tarefas.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    migrate.init_app(app, db)

    @app.route("/")
    def index():
        tarefas = Tarefa.query.order_by(Tarefa.id.desc()).all()
        return render_template("index.html", tarefas=tarefas)

    @app.route("/adicionar", methods=["POST"])
    def adicionar():
        titulo = request.form.get("tarefa", "").strip()
        if titulo:
            db.session.add(Tarefa(titulo=titulo))
            db.session.commit()
        return redirect(url_for("index"))

    @app.route("/deletar/<int:id>", methods=["POST"])
    def deletar(id):
        tarefa = Tarefa.query.get_or_404(id)
        db.session.delete(tarefa)
        db.session.commit()
        return redirect(url_for("index"))
    
    @app.route("/concluir/<int:id>", methods=["POST"])
    def concluir(id):
        tarefa = Tarefa.query.get_or_404(id)
        tarefa.concluida = True
        db.session.commit()
        return redirect(url_for("index"))

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
