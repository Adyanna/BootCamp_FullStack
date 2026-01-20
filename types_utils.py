from enum import IntEnum,Enum


class GameChoice(IntEnum):
    """Representa las posibles elecciones en el juego."""
    LEAVE_GAME = 0
    ROCK = 1
    PAPER = 2
    SCISSORS = 3
    LIZARD = 4 #LAGARTO
    SPOCK = 5
    KNIFE = 6 #CUCHILLITO
    BIN = 7 #PAPELERA

class GameResult(Enum):
    """Representa el resultado de una partida."""
    HUMAN_WINS = "human"
    COMPUTER_WINS = "computer"
    DRAW = "draw"

CHOISE_LABELS = {GameChoice.LEAVE_GAME:"Salir del juego",
                 GameChoice.ROCK:"Roca 🗿",
                 GameChoice.PAPER:"Papel 📄",
                 GameChoice.SCISSORS:"Tijeras ✂️",
                 GameChoice.LIZARD:"Lagarto",
                 GameChoice.SPOCK: "Spock",
                 GameChoice.KNIFE: "Cuchillito",
                 GameChoice.BIN:"Papelera"
                 }

MESSAGE_RESULT = {
    GameResult.HUMAN_WINS: "Gana el Humano! 💂",
    GameResult.COMPUTER_WINS: "Gana la computadora! 🤖",
    GameResult.DRAW:"Es un empate 🤝"
}

