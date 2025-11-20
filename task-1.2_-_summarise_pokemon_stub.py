
import httpx


def summarise_pokemon(name):
    
    url = f"https://pokeapi.co/api/v2/pokemon/{name.lower()}"

    try:
        response = httpx.get(url, timeout=10.0)
    except Exception as exc:
        print(f"Request failed: {exc}")
        return

    if response.status_code == 200:
        try:
            data = response.json()
        except ValueError:
            print("Failed to parse JSON response")
            return

        pokemon_name = data.get("name", name)
        types = [t["type"]["name"] for t in data.get("types", [])]
        stats = {s["stat"]["name"]: s["base_stat"] for s in data.get("stats", [])}
        image_url = data.get("sprites", {}).get("front_default")

        print(f"Name: {pokemon_name.capitalize()}")
        print(f"Types: {', '.join(types) if types else 'Unknown'}")
        print("Base Stats:")
        for stat, value in stats.items():
            print(f"  {stat.capitalize()}: {value}")
        print(f"Image URL: {image_url}")
    elif response.status_code == 404:
        print(f"Error: Pokémon '{name}' not found!")
    else:
        print(f"Error: received status code {response.status_code}")


if __name__ == "__main__":
    summarise_pokemon("squirtle")

    """
    Hints:
    - Use data['types'] for the Pokémon’s types.
    - Use data['stats'] for the Pokémon’s base stats.
    - Use a loop to format and display lists or dictionaries.
    """
    #     print(f"Error: Pokémon '{name}' not found!")
