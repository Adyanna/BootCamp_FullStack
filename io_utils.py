from .types_utils import GameChoice,CHOISE_LABELS,MESSAGE_RESULT
from pyfiglet import Figlet

def show_menu():
    print("\nSelecciona una de las siguientes opciones: \n")
    for d in GameChoice:
        if d != GameChoice.LEAVE_GAME:
            print(f"{CHOISE_LABELS[d]}: {d.value}")
    print("-" *30)
    print(f"{CHOISE_LABELS[GameChoice.LEAVE_GAME]}: {GameChoice.LEAVE_GAME.value}")



def read_user_choice():
    """Versión ingenua que explota con input inválido."""
    seleccion=""
    while True:
        show_menu()
        user_input = input("\nTu elección: ").strip()      
        try:
            #print("Entro")
            return GameChoice(int(user_input))  # Convertimos a int, luego a GameChoice
        except Exception as error:
            #imprimo el error y palmo
            print(f"\nValor no valido! intenta nuevamente")


def print_result(GResult):
    print(MESSAGE_RESULT[GResult])

def display_banner():
    f = Figlet(font='slant')
    print(f.renderText('RPS'))
    print("Piedra, Papel y Tijera!")
    print("=" * 30)