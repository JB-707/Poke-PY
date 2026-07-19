# Pokedox

Small CLI tool that fetches basic Pokémon data from the PokeAPI and displays a concise summary.

## Requirements
- Python 3.8+
- `requests` library

Install dependencies:

```bash
pip install requests
```

## Usage

Run the program and enter a Pokémon name when prompted:

```bash
python3 Pokedox.py
```

Example input/output:

```
Welcome to the Python Pokedox! Please enter a Pokemon name: pikachu
Name: pikachu
ID: 25
Height: 4
Type(s): electric
Abilities: static, lightning-rod
```

Notes
- The program uses the PokeAPI (`https://pokeapi.co/api/v2/pokemon/{name}`).
- The script checks HTTP status and avoids parsing responses when the request fails.
- If you want more fields (moves, sprites, stats), edit `Pokedox.py` and expand `parced_data()`.

## License
MIT
