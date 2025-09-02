from entrada import entrada, entrada_tarefa
from saida import limpar_tela
from agenda import adicionar_tarefa, listar_tarefas, excluir_tarefa

def menu_opcoes():
    menu = '''
    ==========================================
            Agenda de Tarefas
    ==========================================

        1) Cadastrar Tarefa
        2) Excluir Tarefa
        3) Listar Tarefas
        4) Sair
    '''
    
    limpar_tela(0)
    print(menu)

def selecionar_opcao():
    while True:
        opcao_in = entrada('Escolha uma opção: ')
        
        try:
            opcao = int(opcao_in)
        except ValueError:
            print('Opção inválida! Digite um número entre 1 e 4\n\n')
            continue
        
        limpar_tela(0.5)
        
        match opcao:
            case 1:
                tarefa = entrada_tarefa()
                status = adicionar_tarefa(tarefa)
                if status:
                    print('Cadastro realizado com sucesso!')
            case 2:
                id_in = entrada('Digite o ID da tarefa a excluir: ')
                try:
                    id_tarefa = int(id_in)
                    if excluir_tarefa(id_tarefa):
                        print('Tarefa excluída com sucesso!')
                    else:
                        print('Tarefa não encontrada.')
                except ValueError:
                    print('Digite um número válido!')
            case 3:
                listar_tarefas()
            case 4:
                print("Saindo do programa... Até logo!")
                break
            case _:
                print('Escolha uma opção entre 1 e 4!')
                
        limpar_tela(1.5)
        menu_opcoes()
