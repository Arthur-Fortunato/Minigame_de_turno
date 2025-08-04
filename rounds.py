from random import randint
from hero import *
from mobs import *
import time

def atq_heroi(heroi, vida_mob):
    crit_chance_heroi = randint(0, 1)
    if crit_chance_heroi == 1:
        print(f"{heroi.nome} acertou um crítico --> {heroi.critico}")
        vida = vida_mob - heroi.critico    
    else:
        print(f"{heroi.nome} acertou um ataque básico --> {heroi.dano}")
        vida = vida_mob - heroi.dano 
    return vida

def atq_mob(mob, vida_heroi):
    crit_chance_mob = randint(0, 2)
    if crit_chance_mob == 2:
        print(f"{mob.nome} acertou um crítico --> {mob.critico}")
        vida = vida_heroi - mob.critico 
    else:
        print(f"{mob.nome} acertou um ataque básico --> {mob.dano}")
        vida = vida_heroi - mob.dano
    return vida

def round(heroi, mob, vida_heroi, vida_mob):
    while vida_heroi >= 0 or vida_mob >= 0:

        print()
        print(f"{heroi.nome} ataca... ")
        vida_mob = atq_heroi(heroi, vida_mob)
        time.sleep(2)
        if vida_mob <= 0:
            print(f"Vida atual do(a) {mob.nome} -> 0")
            print(f"{mob.nome} foi derrotado!")
            break            
        print(f"Vida atual do(a) {mob.nome} -> {vida_mob}")
        time.sleep(3)
        print()
        
        print(f"{mob.nome} ataca... ")
        vida_heroi = atq_mob(mob, vida_heroi)
        time.sleep(2)
        if vida_heroi <= 0:
            print(f"Vida atual do(a) {heroi.nome} -> 0")
            print(f"{heroi.nome} foi derrotado!")
            break
        print(f"Vida atual do(a) {heroi.nome} -> {vida_heroi}")
        time.sleep(3)
        print()
    return vida_heroi