import os

TODO_FILE = "todos.txt"

def load_todos():
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def save_todos(todos):
    with open(TODO_FILE, "w", encoding="utf-8") as f:
        f.write("
".join(todos) + ("
" if todos else ""))

def main():
    todos = load_todos()
    while True:
        print("
TODOs:")
        for idx, todo in enumerate(todos, start=1):
            print(f" {idx}. {todo}")
        print("
Commands: add <task>, done <num>, quit")
        command = input("> ").strip()
        if command == "quit":
            save_todos(todos)
            break
        elif command.startswith("add "):
            todos.append(command[4:].strip())
        elif command.startswith("done "):
            try:
                index = int(command.split()[1]) - 1
                todos.pop(index)
            except Exception:
                print("Invalid task number")
        else:
            print("Unknown command")

if __name__ == "__main__":
    main()
