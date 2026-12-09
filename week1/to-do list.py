# to-do list
FILENAME = "todos.txt"

def load_todos():
    try:
        with open(FILENAME, "r") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        return []
    except IOError as e:
        print(f"Error: {e}")
        return []
def save_todos(todos):
    try:
        with open(FILENAME, "w") as file:
            for item in todos:
                file.write(item + "\n")
    except IOError as e:
        print(f"Error: {e}")

def add_todo(todos):
    task = input("Enter a to-do item: ").strip()
    if task:
        todos.append(task)
        save_todos(todos)
        print("To-do added")
    else:
        print("Task cannot be empty.")
def view_todos():
    todos = load_todos()
    if not todos:
        print("\nto-do list is empty.")
        return
    print("\nTo-Do List")
    for index, task in enumerate(todos, start=1):
        print(f"{index}. {task}")

def main():
    todos = load_todos()
    while True:
        print("1.add")
        print("2.view")
        print("3.exit") 
        choice=input("Enter a choice(1-3):").strip()
        if choice == "1":
            add_todo(todos)
        elif choice== "2":
            view_todos()
        elif choice == "3":
            print("exit")
            break
        else:
            print("Invalid")
if __name__ == "__main__":
    main()

    