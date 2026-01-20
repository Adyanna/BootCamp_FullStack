from pyfiglet import Figlet
from enum import Enum, auto
import random 

class options(Enum):
    rock = 1
    paper = 2
    scissors = 3
    leave = 0

class result(Enum):
    won = auto()
    lose = auto()
    draw = auto()

condiciones = {options.paper:[options.rock],options.rock:[options.scissors],options.scissors:[options.paper]}

def display_banner():
    f = Figlet(font='slant')
    print(f.renderText('Juego de Piedra Papel y Tijera'))

def valid_option(data):
    return int(data) in options

def user_choise(data):
    return options(data)

def is_exist(user_option):
    #print(user_option in options)
    return  user_option in options

def generate_compiter_choise():
    user_choise = random.randrange(0,2)
    return options(user_choise)

def evaluate_move(user_option,comp_option):
    resp = result.lose
    if user_choise==comp_option:
        resp = result.draw
    elif comp_option in condiciones[user_option]:
        #if comp_option in selecction:
        resp = result.won
    return resp

def print_result(result_game):
    message=""
    if result_game==result.draw:
        message="Es un empate"
    elif result_game==result.won:
        message="Tu Ganaste!"
    else:
        message="Tu Perdiste"
    
    print(message)
        




    
    