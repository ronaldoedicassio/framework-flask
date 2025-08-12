from flask import Blueprint, render_template, request, redirect, jsonify
from models.tarefa_model import TarefaModel

tarefa_bp = Blueprint('tarefa_bp', __name__)
tarefas_model = TarefaModel()

@tarefa_bp.route('/')
def index():
    tarefas = tarefas_model.listar()
    return render_template('index.html', tarefas=tarefas)

@tarefa_bp.route('/api/tarefas', methods=['GET'])
def listar_json():
    tarefas = tarefas_model.listar()
    return jsonify(tarefas)

@tarefa_bp.route('/adicionar', methods=['POST'])
def adicionar():
    tarefa = request.form['tarefa']
    tarefas_model.adicionar(tarefa)
    return redirect('/')

@tarefa_bp.route('/deletar/<int:indice>', methods=['POST'])
def deletar(indice):
    tarefas_model.deletar(indice)
    return redirect('/')
