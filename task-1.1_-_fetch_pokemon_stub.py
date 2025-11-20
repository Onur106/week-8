"""
Exercise 1.1: Fetch and Display a Pokémon (Stub)
- Fetch Pokémon data from the PokéAPI.
- Pretty-print the raw JSON response.
"""

import httpx
import json


def fetch_pokemon(name):
    """Fetch Pokémon data from the PokéAPI and display raw JSON."""
    # Construct the URL using the Pokémon name
    url = f"https://pokeapi.co/api/v2/pokemon/{name.lower()}"

    # Make a GET request to the URL with httpx
    try:
        response = httpx.get(url, timeout=10.0)
    except Exception as exc:
        print(f"Request failed: {exc}")
        return

    # Check if the response is successful (status_code == 200)
    if response.status_code == 200:
        try:
            data = response.json()
        except ValueError:
            print("Failed to parse JSON response")
            return

        # Pretty-print the JSON
        print(json.dumps(data, indent=4))
    elif response.status_code == 404:
        print(f"Pokémon '{name}' not found (404)")
    else:
        print(f"Error: received status code {response.status_code}")

if __name__ == "__main__":
    # Quick example: change the name below or pass another one
    # Note: this requires network access and `httpx` installed in the environment
    fetch_pokemon("squirtle")

"""
Hints:
- Use httpx.get(url) to fetch the data.
- Use response.json() to parse the JSON.
- Use json.dumps(data, indent=4) to pretty-print the JSON.
"""
