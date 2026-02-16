from pathlib import Path
from typing import List, Dict


def get_cats_info(path: str | Path) -> List[Dict[str, str]]:
    """
    Reads a file with cats data and returns a list of dictionaries.
    
    Parameters:
        path(str | Path): path to the file with cats data

    Returns:
        list(dict): list of cats info dictionaries
        list(): empty list if exeption error occurs
    """
    try:
        # Normalize the input to Path type
        path = Path(path)
        result = []

        # Opening the file in read mode and utf-8 encoding
        with open(path, "r", encoding="utf-8") as f:
            # iterating lines
            for line in f:
                # formatting and assigning data to variables
                cat_id, name, age = line.strip().split(",")
                # appending result list with a dictionary
                result.append({
                    "id": cat_id,
                    "name": name,
                    "age": age,
                })

        # returning the result
        return result
        
    # handling invalid path
    except FileNotFoundError:
        print("File does not exist")
        return []

    # handling corrupt file
    except (ValueError, IndexError):
        print("File is corrupted")
        return []


def main():
    p = Path('cats.txt').absolute()
    cats_info = get_cats_info(p)
    print(cats_info)


if __name__ == "__main__":
    main()