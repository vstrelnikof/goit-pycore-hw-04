def total_salary(path: str) -> tuple[int, float]:
    try:
        with open(path, "r", encoding="utf-8") as file:
            salaries = []
            for line in file:
                try:
                    _, salary = line.strip().split(",")
                    salaries.append(int(salary))
                except ValueError:
                    print(f"Помилка у рядку: {line.strip()}")
            if not salaries:
                return 0, 0
            total = sum(salaries)
            average = total / len(salaries)
            return total, average
    except FileNotFoundError:
        print("Файл не знайдено!")
        return 0, 0

if __name__ == "__main__":
    total, average = total_salary("salary_file.txt")
    print(f"Загальна сума: {total}, Середня зарплата: {average}")
