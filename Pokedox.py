import requests as r 
#PokeAPI = "https://pokeapi.co/api/v2/pokemon/ pokemon_name"


design = r"""
.______     ______    __  ___  _______            .______   ____    ____ 
|   _  \   /  __  \  |  |/  / |   ____|           |   _  \  \   \  /   / 
|  |_)  | |  |  |  | |  '  /  |  |__    ______    |  |_)  |  \   \/   /  
|   ___/  |  |  |  | |    <   |   __|  |______|   |   ___/    \_    _/   
|  |      |  `--'  | |  .  \  |  |____            |  |          |  |     
| _|       \______/  |__|\__\ |_______|           | _|          |__|
"""


def parced_data(data): # formats data given from API into a simpler to read format
    name = data.get("name", "unknown")
    id = data.get("id", "unknown")
    height = data.get("height", "unknown")
    types = [t.get("type", {}).get("name") for t in data.get("types", [])]
    # remove duplicates while preserving order
    unique_types = list(dict.fromkeys([t for t in types if t]))
    pokemon_type = ", ".join(unique_types) or "unknown"
    abilities = [ability.get("ability", {}).get("name") for ability in data.get("abilities", [])]
    unique_abilities = list(dict.fromkeys([a for a in abilities if a]))
    abilities_str = ", ".join(unique_abilities) or "none"
    return f"Name: {name}\nID: {id}\nHeight: {height}\nType(s): {pokemon_type}\nAbilities: {abilities_str}"

def main():
    print(design)
    user_input = input("Welcome to the Python Pokedox! Please enter a Pokemon name: ").lower()
    try:
        response = r.get(f"https://pokeapi.co/api/v2/pokemon/{user_input}")
        response.raise_for_status() # Raise an error for bad responces
            # Safe to parse JSON now because we returned on errors above
        print(f"here is the data for {user_input}:\n{parced_data(response.json())}")
    except r.exceptions.HTTPError:
        print("Pokemon not found. Please check the pokemon name and try again.")
        return
    except Exception as e:
        print(f"An error occurred: {e}")
        return
    

if __name__ == "__main__":
    main()



    

