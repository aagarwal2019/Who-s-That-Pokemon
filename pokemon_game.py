from utils import normalize_text, format_name, get_silhouette, print_divider

def play_game(pokemon):
    print("\n🎮 Who's That Pokémon?\n")
    print_divider()

    score = 100
    attempts = 5

    hints = [
        f"Type(s): {', '.join(pokemon['types'])}",
        f"Height: {pokemon['height']}",
        f"Weight: {pokemon['weight']}",
        f"Base Stat Total: {pokemon['stats']}",
        f"Name: {get_silhouette(pokemon['name'])}"
    ]

    for i in range(attempts):
        print(f"Hint {i + 1}: {hints[i]}")
        guess = input("Your guess: ")

        if normalize_text(guess) == normalize_text(pokemon["name"]):
            print(f"\n🎉 Correct! It was {format_name(pokemon['name'])}!")
            print(f"🏆 You scored {score} points!")
            return score

        score -= 20
        remaining = attempts - i - 1
        if remaining > 0:
            print(f"❌ Nope, try again. ({remaining} guess{'es' if remaining > 1 else ''} left)\n")

    print(f"\n😭 Out of guesses! The Pokémon was {format_name(pokemon['name'])}.")
    return 0
