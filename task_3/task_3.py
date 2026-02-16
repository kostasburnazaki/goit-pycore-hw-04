from pathlib import Path
from colorama import Fore
import sys


def parse_lib(path: Path, level=0):
    """
    Constucts directory tree visualization
    
    Parameters:
        path (Path): path to the directory you want to visualize
    
        level (int): default paramenter
    """

    # Creating initial indentation
    indent = "  " * level
    
    # Iterating though the folder
    for el in path.iterdir():

        # handling directories
        if el.is_dir():
            print(Fore.GREEN + f"{indent}{el.name}/")
            parse_lib(el, level + 1)

        # handling files
        else:
            print(Fore.RED + f"{indent}{el.name}")


def main():
    if len(sys.argv) != 2:
        print("Usage: python hw03.py <directory_path>")
        sys.exit(1)

    p = Path(sys.argv[1])

    if not p.exists():
        print("Error: path does not exist")
        sys.exit(1)

    if not p.is_dir():
        print("Error: path is not a directory")
        sys.exit(1)

    parse_lib(p)


if __name__ == "__main__":
    main()