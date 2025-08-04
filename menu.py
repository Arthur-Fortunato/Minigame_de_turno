from util import *

def menu():
    print("1 - Guerreiro")
    print("2 - Mago")
    print("3 - Assassino")
    
def entrar_opcao():
    menu()
    while True:
        try:
            opt = entrar_num_inteiro('Escolha o seu herói: ')
            if opt < 1 or opt > 3:
                continue
            return opt
        except:
            print("Erro: entre com uma opção válida.")