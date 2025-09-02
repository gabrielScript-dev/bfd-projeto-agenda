from agenda import criar_tarefa

def entrada(msg: str):
    return input(msg)

def entrada_tarefa():
    nome_in = entrada('Informe o nome da tarefa: ')
    descricao_in = entrada('Informe sua descrição: ')
    return criar_tarefa(nome=nome_in, descricao=descricao_in)
