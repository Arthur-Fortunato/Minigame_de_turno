from menu import *
from hero import *
from mobs import *
from rounds import *

goblin = Goblin()
orc = Orc()
dragao = Dragrao()

vida_goblin = goblin.vida
vida_orc = orc.vida
vida_dragao = dragao.vida

def selecao_heroi():
    escolha = entrar_opcao()
    match escolha:
        case 1:
            guerreiro = Guerreiro()
            hp_restante = round(guerreiro, goblin, guerreiro.vida, vida_goblin)
            hp_restante = round(guerreiro, orc, hp_restante, vida_orc)
            hp_restante = round(guerreiro, dragao, hp_restante, vida_dragao)
        case 2:
            mago = Mago()
            hp_restante = round(mago, goblin, mago.vida, vida_goblin)
            hp_restante = round(mago, orc, hp_restante, vida_orc)
            hp_restante = round(mago, dragao, hp_restante, vida_dragao)
        case 3:
            assassino = Assassino()
            hp_restante = round(assassino, goblin, assassino.vida, vida_goblin)
            hp_restante = round(assassino, orc, hp_restante, vida_orc)
            hp_restante = round(assassino, dragao, hp_restante, vida_dragao)
        case _:
            print("Erro: entrada inválida.")   
    
if __name__ == "__main__":
    selecao_heroi()