from game.io_utils import display_banner,print_result,read_user_choice,game_type
from game.logic_utils import is_exit,generate_computer_choice,evaluate_move
from game.types_utils import GameChoice,GameResult,CHOISE_LABELS
from game.rules import GAMES


def game_loop():
    """
    Inicia el bucle del juego.
    """

    display_banner()
    gameMode =  game_type()
    valid_move = gameMode['valid_moves']
    rules = gameMode['rules']
    while True:
        
        user_choice = read_user_choice(valid_move)
        if not is_exit(user_choice):
            comp_choice = generate_computer_choice(valid_move)
            print(f"\nEl computado elige: {CHOISE_LABELS[comp_choice]}")
            result = evaluate_move(user_choice, comp_choice,rules)
            print_result(result)
        else:
            print("\n Hasta la proxima!")
            break
            
if __name__ == "__main__":
    try:
        game_loop()
    except Exception as error:
        print(f"el error es: {error}") 

