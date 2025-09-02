id = 0
lista_tarefas = list()

def criar_tarefa(nome: str, descricao: str, status: bool = True):
    global id
    
    tarefa_dict = {
        "id": id,
        "nome": nome,
        "descricao": descricao,
        "status": status
    }
    
    id += 1
    return tarefa_dict

def adicionar_tarefa(tarefa: dict):
    lista_tarefas.append(tarefa)
    return True

def listar_tarefas():
    if not lista_tarefas:
        print("Nenhuma tarefa cadastrada.\n")
        return
    
    print("===== Lista de Tarefas =====")
    for tarefa in lista_tarefas:
        print(f"ID: {tarefa['id']}")
        print(f"Nome: {tarefa['nome']}")
        print(f"Descrição: {tarefa['descricao']}")
        print(f"Status: {'Ativa' if tarefa['status'] else 'Concluída'}")
        print("-" * 30)
        
    input()

def excluir_tarefa(id_tarefa: int):
    for tarefa in lista_tarefas:
        if tarefa["id"] == id_tarefa:
            lista_tarefas.remove(tarefa)
            return True
    return False
