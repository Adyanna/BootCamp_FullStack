from .types_utils import GameChoice,VALID_MOVES,GameResult,CHOISE_LABELS
from random import choice 

WINS_AGAINST = { GameChoice.ROCK:{GameChoice.SCISSORS},
                 GameChoice.PAPER:{GameChoice.ROCK},
                 GameChoice.SCISSORS:{GameChoice.PAPER}
                }

def is_exit(choise):
    return choise == GameChoice.LEAVE_GAME

def generate_computer_choice():
    return choice(list(VALID_MOVES))

def evaluate_move(user_option,comp_option):
    if user_option==comp_option:
        return GameResult.DRAW
    elif comp_option in WINS_AGAINST[user_option]:
        return GameResult.HUMAN_WINS
    else: 
        return GameResult.COMPUTER_WINS
