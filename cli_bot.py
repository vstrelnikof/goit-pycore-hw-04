def parse_input(user_input: str) -> tuple[str, list[str]]:
    """Розбирає введений рядок на команду та аргументи"""
    cmd, *args = user_input.strip().split()
    cmd = cmd.lower()
    return cmd, args

def add_contact(args, contacts) -> str:
    """Додає новий контакт"""
    if len(args) != 2:
        return "Invalid arguments. Use: add [name] [phone]."
    name, phone = args
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts) -> str:
    """Змінює номер телефону існуючого контакту"""
    if len(args) != 2:
        return "Invalid arguments. Use: change [name] [new_phone]."
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return "Contact updated."
    else:
        return "Contact not found."

def show_phone(args, contacts) -> str:
    """Показує номер телефону за ім'ям."""
    if len(args) != 1:
        return "Invalid arguments. Use: phone [name]."
    name = args[0]
    if name in contacts:
        return contacts[name]
    else:
        return "Contact not found."

def show_all(contacts) -> str:
    """Виводить усі контакти"""
    if not contacts:
        return "No contacts saved."
    return "\n".join([f"{name}: {phone}" for name, phone in contacts.items()])

def main() -> None:
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()