import requests
import random

def get_random_pokemon():
    # Get list of all Pokemon
    url = "https://pokeapi.co/api/v2/pokemon?limit=1025"
    response = requests.get(url)
    pokemon_list = response.json()["results"]
    
    # Pick a random Pokemon
    random_pokemon = random.choice(pokemon_list)
    pokemon_url = random_pokemon["url"]
    
    # Get detailed data for that Pokemon
    data = requests.get(pokemon_url).json()

    pokemon = {
        "name": data["name"],
        "types": [t["type"]["name"] for t in data["types"]],
        "height": data["height"],
        "weight": data["weight"],
        "stats": sum(stat["base_stat"] for stat in data["stats"]),
        "image": data["sprites"]["front_default"]
    }

    return pokemon

if __name__ == "__main__":
    pokemon = get_random_pokemon()
    print(pokemon)
