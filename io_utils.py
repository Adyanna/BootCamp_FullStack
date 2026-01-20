from .types_utils import GameChoice,CHOISE_LABELS,MESSAGE_RESULT
from .rules import GAMES
from pyfiglet import Figlet



def show_menu(valid_moves): #se modifico para que muestre solo las opciones de la modalidad de juego
    print("\nSelecciona una de las siguientes opciones: \n")
    sorted_move = sorted(valid_moves,key=lambda x:x.value)
    for move in sorted_move:
        #if d != GameChoice.LEAVE_GAME and d in GAMES[gameMode.name]["valid_moves"]:
        print(f"{move.value}: {CHOISE_LABELS[move]}")
    print("-" *30)
    print(f"{CHOISE_LABELS[GameChoice.LEAVE_GAME]}: {GameChoice.LEAVE_GAME.value}")



def read_user_choice(valid_move): #se anadie el parametro de la modalidad de juego
    """Solicita la opcion a seleccionar al usuario, validando que este exista en la lista"""
    allowed = valid_move|{GameChoice.LEAVE_GAME}
    while True:
        show_menu(valid_move)
        user_input = input("\nTu elección: ").strip()      
        try:
            choise = GameChoice(int(user_input)) 
            if choise in allowed:
                return choise
            #else:
            print(f"\nEsta opcion no esta disponible en el juego! intenta nuevamente")
        except Exception as error:
            print(f"\nValor no valido! intenta nuevamente")


def print_result(GResult):
    print(MESSAGE_RESULT[GResult])

def display_banner():
    f = Figlet(font='slant')
    print(f.renderText('RPS'))
    print("Piedra, Papel, Tijera.... y mas!")
    print("=" * 30)

def game_type():
    print("\nEscoge la modalidad de juego")
    keys_game=list(GAMES.keys())
    for key,value in enumerate(keys_game,1):        
        print(f"{key}: {value}")

    while True:
        mode = input("Tu eleccion: ").strip()
        try:
            index = int(mode)-1
            if 0<= index < len(keys_game):
                selected_key = keys_game[index]
                print(f"\n Vamos a jugar {selected_key}")
                return GAMES[selected_key]
        except ValueError:
            pass #print("\nOpcion no Valida!")
    #print("\nOpcion no Valida!")