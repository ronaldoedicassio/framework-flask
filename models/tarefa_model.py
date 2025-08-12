class TarefaModel:
    def __init__(self):
        self.tarefas = []

    def listar(self):
        return self.tarefas

    def adicionar(self, tarefa):
        self.tarefas.append(tarefa)

    def deletar(self, indice):
        if 0 <= indice < len(self.tarefas):
            self.tarefas.pop(indice)