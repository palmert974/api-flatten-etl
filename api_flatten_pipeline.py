"""
Assignment 3: Flatten an API Response
Complete ETL Pipeline with API extraction and pandas.json_normalize
"""

import pandas as pd
import requests
from pandas import DataFrame
from typing import Dict, Any

# Constants (following teacher's pattern)
POKEAPI_URL = "https://pokeapi.co/api/v2/pokemon/pikachu"


def extract_data(api_url: str) -> Dict[Any, Any] | None:
    """Extract: Fetch data from PokeAPI"""
    try:
        print("=== EXTRACT: Fetching data from PokeAPI ===")
        print(f"URL: {api_url}")

        # Send the GET request
        response = requests.get(api_url)
        response.raise_for_status()  # raises an error for non-200 responses

        print("Request successful!")

        # Convert the response body into a Python Dictionary
        pokemon_data = response.json()

        print(f"Pokemon Name: {pokemon_data['name'].capitalize()}")
        print(f"Base Experience: {pokemon_data['base_experience']}")
        print(f"Number of abilities: {len(pokemon_data['abilities'])}")
        print(f"Number of types: {len(pokemon_data['types'])}")

        return pokemon_data

    except requests.exceptions.RequestException as e:
        print(f"Error: HTTP request failed: {e}")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"Error: HTTP error occurred: {e}")
        return None
    except Exception as e:
        print(f"Error: Unexpected error: {e}")
        return None


def transform_data(pikachu: Dict[Any, Any]) -> tuple[DataFrame, DataFrame]:
    """Transform: Flatten nested JSON using pandas.json_normalize"""
    print("\n=== TRANSFORM: Flattening nested JSON data ===")

    # Step 1: Flatten abilities data
    print("\nFlattening abilities data...")
    abilities_df = pd.json_normalize(
        pikachu,
        record_path="abilities",
        meta=["id", "name"],
        sep="_"
    )

    # Select and reorder columns for abilities
    abilities_df = abilities_df[[
        "id", "name", "ability_name", "is_hidden", "slot"
    ]]

    print(f"Abilities DataFrame shape: {abilities_df.shape}")
    print("Abilities columns:", abilities_df.columns.tolist())
    print("\nAbilities preview:")
    print(abilities_df)

    # Step 2: Flatten types data
    print("\nFlattening types data...")
    types_df = pd.json_normalize(
        pikachu,
        record_path="types",
        meta=["id", "name"],
        sep="_"
    )

    # Select and reorder columns for types
    types_df = types_df[[
        "id", "name", "type_name", "slot"
    ]]

    print(f"Types DataFrame shape: {types_df.shape}")
    print("Types columns:", types_df.columns.tolist())
    print("\nTypes preview:")
    print(types_df)

    return abilities_df, types_df


def load_data(abilities_df: DataFrame, types_df: DataFrame) -> None:
    """Load: Export flattened data to CSV files"""
    print("\n=== LOAD: Exporting to CSV files ===")

    # Export abilities DataFrame
    abilities_filename = "pokemon_abilities.csv"
    abilities_df.to_csv(abilities_filename, index=False)
    print(f"Abilities data exported to: {abilities_filename}")

    # Export types DataFrame
    types_filename = "pokemon_types.csv"
    types_df.to_csv(types_filename, index=False)
    print(f"Types data exported to: {types_filename}")

    # Summary statistics
    print(f"\nSummary:")
    print(f"- Total abilities exported: {len(abilities_df)}")
    print(f"- Total types exported: {len(types_df)}")
    print(f"- Files created: {abilities_filename}, {types_filename}")


def main():
    """Main ETL pipeline execution"""
    print("=== API FLATTEN PIPELINE START ===")

    # Extract
    pikachu = extract_data(POKEAPI_URL)
    if pikachu is None:
        print("Failed to extract data. Exiting pipeline.")
        return

    # Transform
    abilities_df, types_df = transform_data(pikachu)

    # Load
    load_data(abilities_df, types_df)

    print("\n=== API FLATTEN PIPELINE COMPLETE ===")
    print("Successfully extracted, transformed, and loaded PokeAPI data!")


if __name__ == "__main__":
    main()