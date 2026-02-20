import pprint

def get_cats_info(path: str) -> list:
    cats = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                try:
                    cat_id, name, age = line.strip().split(",")
                    cats.append({"id": cat_id, "name": name, "age": age})
                except ValueError:
                    print(f"Помилка у рядку: {line.strip()}")
        return cats
    except FileNotFoundError:
        print("Файл не знайдено!")
        return []

if __name__ == "__main__":
    cats_info = get_cats_info("cats_file.txt")
    pprint.pprint(cats_info, indent=4)