from .types_utils import GameChoice,GameResult,CHOISE_LABELS
from .rules import GAMES
from random import choice 

def is_exit(choise):
    return choise == GameChoice.LEAVE_GAME

def generate_computer_choice(validMoves): 
    return choice(list(validMoves))

def evaluate_move(user_option,comp_option,RULES): #se aniade el parametros Rule
    if user_option==comp_option:
        return GameResult.DRAW
    elif comp_option in RULES[user_option]:
        return GameResult.HUMAN_WINS
    else: 
        return GameResult.COMPUTER_WINS
