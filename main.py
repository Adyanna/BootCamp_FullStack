from game.io_utils import display_banner,print_result,read_user_choice
from game.logic_utils import is_exit,generate_computer_choice,evaluate_move
from game.types_utils import GameChoice,GameResult,CHOISE_LABELS


def game_loop():
    """
    Inicia el bucle del juego.
    """
    display_banner()

    while True:
        user_choice = read_user_choice()
        if not is_exit(user_choice):
            comp_choice = generate_computer_choice()
            print(f"\nEl computado elige: {CHOISE_LABELS[comp_choice]}")
            result = evaluate_move(user_choice, comp_choice)
            print_result(result)
        else:
            print("\n Hasta la proxima!")
            break
            


if __name__ == "__main__":
    try:
        game_loop()
    except Exception as error:
        print(f"el error es: {error}") 

