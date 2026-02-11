from pokeapi import get_random_pokemon
from pokemon_game import play_game  # or game if you renamed back
from utils import ask_play_again

def main():
    while True:
        pokemon = get_random_pokemon()
        play_game(pokemon)

        if not ask_play_again():
            print("\nThanks for playing! 👋")
            break

if __name__ == "__main__":
    main()
