"""
Exercise 1.3: Custom Output (Raw vs Summary) (Stub)
- Fetch Pokémon data from the PokéAPI.
- Display either the full raw JSON or a summarised version based on a parameter.
"""

import httpx
import json

def fetch_pokemon_custom(name, display_raw=False):
    """Fetch Pokémon details and display either raw JSON or a summary."""
    # TODO: Construct the URL using the Pokémon name
    url = f"https://pokeapi.co/api/v2/pokemon/{name.lower()}"
    # TODO: Make a GET request to the URL
    response = httpx.get(url, timeout=10.0)
    # TODO: Check if the response is successful (status_code == 200)
    pass
    if response.status_code == 200:
        data = response.json()
        # TODO: Parse the JSON response
        
    
        if display_raw:
            print(json.dumps(data, indent=4))
        else:
            pokemon_name = data.get("name", name)
            types = [t["type"]["name"] for t in data.get("types", [])]
            stats = {s["stat"]["name"]: s["base_stat"] for s in data.get("stats", [])}
            image_url = data.get("sprites", {}).get("front_default")
            
            # TODO: Print the details in a readable format
    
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
    # TODO: Print an error message if the Pokémon is not found

if __name__ == "__main__":
    
# Example usage
    fetch_pokemon_custom("squirtle")  # Display summary by default
    #fetch_pokemon_custom("squirtle", display_raw=True)  # Display raw JSON

"""
Hints:
- Use json.dumps(data, indent=4) for raw JSON output.
- Extract specific keys like 'types', 'stats', and 'sprites' for summaries.
- Use if display_raw to toggle between outputs.
"""
