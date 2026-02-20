import sys
from pathlib import Path
from colorama import Fore, init

init(autoreset=True)

def show_directory_structure(path: Path, indent: int = 0) -> None:
    if not path.exists() or not path.is_dir():
        print(Fore.RED + f"Шлях {path} не існує або не є директорією.")
        return
    
    for item in path.iterdir():
        if item.is_dir():
            print(" " * indent + Fore.BLUE + f"{item.name}/")
            show_directory_structure(item, indent + 4)
        else:
            print(" " * indent + Fore.GREEN + item.name)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Вкажіть шлях до директорії як аргумент командного рядка.")
    else:
        directory_path = Path(sys.argv[1])
        show_directory_structure(directory_path)