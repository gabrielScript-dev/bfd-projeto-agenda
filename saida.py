from os import system
from time import sleep

def limpar_tela(tempo: float):
    sleep(tempo)
    system('cls')
