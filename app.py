from flask import Flask, render_template, request, session
from pokeapi import get_random_pokemon
from utils import normalize_text, get_silhouette

app = Flask(__name__)
app.secret_key = "supersecretkey"

@app.route("/", methods=["GET", "POST"])
def home():
    if "pokemon" not in session:
        session["pokemon"] = get_random_pokemon()
        session["score"] = 100
        session["attempts"] = 0
        session["game_over"] = False
        session["won"] = False

    pokemon = session["pokemon"]
    message = ""

    if request.method == "POST":
        if session.get("game_over"):
            # If game is over and user submitted, ignore the guess
            pass
        else:
            guess = request.form.get("guess", "").strip()
            
            if guess:
                if normalize_text(guess) == normalize_text(pokemon["name"]):
                    message = f"🎉 Correct! It was {pokemon['name'].title()}!"
                    session["won"] = True
                    session["game_over"] = True
                else:
                    session["attempts"] += 1
                    session["score"] = max(0, 100 - (session["attempts"] * 20))
                    
                    if session["attempts"] >= 5:
                        message = f"😭 Out of guesses! It was {pokemon['name'].title()}!"
                        session["game_over"] = True
                    else:
                        remaining = 5 - session["attempts"]
                        message = f"❌ Wrong! {remaining} guess{'es' if remaining > 1 else ''} left."

    hints = [
        f"Type(s): {', '.join(pokemon['types'])}",
        f"Height: {pokemon['height']}",
        f"Weight: {pokemon['weight']}",
        f"Base Stat Total: {pokemon['stats']}",
        f"Name: {get_silhouette(pokemon['name'])}"
    ]

    attempts = session.get("attempts", 0)
    displayed_hints = hints[:min(attempts + 1, len(hints))]

    return render_template(
        "index.html",
        hints=displayed_hints,
        image=pokemon.get("image"),
        message=message,
        score=session.get("score", 100),
        attempts=attempts,
        game_over=session.get("game_over", False),
        won=session.get("won", False)
    )

@app.route("/reset", methods=["POST"])
def reset():
    session.clear()
    return home()

if __name__ == "__main__":
    app.run(debug=True)
