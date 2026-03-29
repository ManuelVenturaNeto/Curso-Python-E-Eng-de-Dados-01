import json
from pathlib import Path

import requests

API_URL = "https://pokeapi.co/api/v2/pokemon?limit=200&offset=0"


def fetch_all_pokemon():
    url = API_URL
    all_pokemon = []

    while url:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()
        all_pokemon.extend(data["results"])
        url = data["next"]

        print(f"{len(all_pokemon)} pokemon carregados...")

    return all_pokemon


def main():
    pokemon = fetch_all_pokemon()
    output_file = Path(__file__).with_name("pokemon.json")

    output_file.write_text(
        json.dumps({"total": len(pokemon), "pokemon": pokemon}, indent=2),
        encoding="utf-8",
    )

    print(f"Arquivo salvo em: {output_file}")


if __name__ == "__main__":
    main()
