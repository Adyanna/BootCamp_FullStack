from .types_utils import GameChoice

CLASSIC_RULES = { GameChoice.ROCK:{GameChoice.SCISSORS},
                 GameChoice.PAPER:{GameChoice.ROCK},
                 GameChoice.SCISSORS:{GameChoice.PAPER}
                }
CLASSIC_MOVES = {GameChoice.ROCK,
                 GameChoice.PAPER,
                 GameChoice.SCISSORS}

SPOCK_RULES = { GameChoice.ROCK:{GameChoice.SCISSORS,GameChoice.LIZARD},
                GameChoice.PAPER:{GameChoice.ROCK,GameChoice.SPOCK},
                GameChoice.SCISSORS:{GameChoice.PAPER,GameChoice.LIZARD},
                GameChoice.LIZARD:{GameChoice.PAPER,GameChoice.SPOCK},
                GameChoice.SPOCK:{GameChoice.ROCK,GameChoice.SCISSORS}
                }
SPOCK_MOVES = {GameChoice.ROCK,
                 GameChoice.PAPER,
                 GameChoice.SCISSORS,
                 GameChoice.LIZARD,GameChoice.SPOCK
            }


PAPELERA_RULES = { GameChoice.ROCK:{GameChoice.SCISSORS,GameChoice.KNIFE},
                GameChoice.PAPER:{GameChoice.ROCK,GameChoice.BIN},
                GameChoice.SCISSORS:{GameChoice.PAPER,GameChoice.KNIFE},
                GameChoice.KNIFE:{GameChoice.PAPER,GameChoice.BIN},
                GameChoice.BIN:{GameChoice.ROCK,GameChoice.SCISSORS}
                }
PAPELERA_MOVES = {GameChoice.ROCK,
                 GameChoice.PAPER,
                 GameChoice.SCISSORS,
                 GameChoice.KNIFE,GameChoice.BIN
            }

GAMES = {"CLASSIC": {
        "name":"Piedra Papel y Tijera",
        "rules": CLASSIC_RULES,
        "valid_moves":CLASSIC_MOVES
    },
    "SPOCK": {
        "name":"Piedra Papel, Tijera, Spock y Lagarto",
        "rules": SPOCK_RULES,
        "valid_moves":SPOCK_MOVES
    },
    "PAPELERA": {
        "name":"Piedra Papel, Tijera, Cuchillito y Papelera",
        "rules": PAPELERA_RULES,
        "valid_moves":PAPELERA_MOVES
    }
}