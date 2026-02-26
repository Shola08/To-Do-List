import json
from datetime import datetime, date


def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

tasks = []

try:
    with open("tasks.json", "r") as file:
        tasks = json.load(file)
except FileNotFoundError:
    tasks = []

today = date.today()
overdue_tasks = []


for task in tasks:
    if task["due"] and not task["done"]:
        due_date = datetime.strptime(task["due"], "%Y-%m-%d").date()
        if due_date < today:
            overdue_tasks.append(task)
if overdue_tasks:
    print("\n⚠️ OVERDUE TASKS ⚠️")
    for task in overdue_tasks:
        print(f"- {task['title']} (was due {task['due']})")
    print()

userTask = ''
removeTask = ""
removeTaskDone= ""
removeIndex= None

while True :
    print("\n --- TO DO LIST ---")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Remove a task")
    print("4. Mark task as complete")
    print("5. Edit a task")
    print("6. Delete all completed tasks")
    print("7. Quit")

    choice = input("\nChoose an option (1-7):\n")

    if choice == '1':
        if not tasks:
            print("You have no tasks.")
        else:
            for index, task in enumerate(tasks, start=1):
                status = "✓" if task["done"] else " "
                if task["due"]:
                    due_date = datetime.strptime(task["due"], "%Y-%m-%d").date()
                    if due_date < today and not task["done"]:
                        due_text = f"{due_date} OVERDUE 🔴 "
                    else:
                        due_text = f"Due: {task['due']}"
                else:
                    due_text = "Due: n/a"


                print(f"{index}. [{status}] ({task['priority'].capitalize()}) {task['title']} — {due_text}")



        input("Press enter to continue...")


    elif choice == '2':
        while True:
            userInput = input(
                "Enter a task (type 'done' when finished)\n"
            ).strip().capitalize()
         
            if userInput.lower() == 'done':
                break

            priority = input("Priority (high/medium/low): ").lower()

            if priority not in ["high", "medium", "low"]:
                priority = "medium"

            if userInput == "":
                print("Task cannot be empty.")
                continue

            while True:
                due = input("Due date (YYYY-MM-DD) or press enter to skip: ").strip()
                print('')
                if due == "":
                    due = None
                    break

                try:
                    datetime.strptime(due, "%Y-%m-%d")
                    break
                except ValueError:
                    print("Invalid date format. Use YYYY-MM-DD.")
                


            tasks.append({
                "title": userInput,
                "done": False,
                "priority": priority,
                "due": due
            })
            save_tasks()


    elif choice == '3':
        if not tasks:
            print("You have no uncompleted tasks.")
        else:
            for index, task in enumerate(tasks, start=1):
                print(f"{index}: {task['title']} ")

            while True:
                removeTask = input(
                    "Enter the task number to remove (or type 'done' to cancel): "
                )

                if removeTask.lower() == 'done':
                    break

                if not removeTask.isdigit():
                    print("Please enter a valid number.")
                    continue

                removeIndex = int(removeTask)

                if 1 <= removeIndex <= len(tasks):
                    removed = tasks.pop(removeIndex - 1)
                    save_tasks()
                    # removedTitle = removed["title"]
                    print(f"Task '{removed['title']}' removed successfully.")

                    break
                else:
                    print("Number out of range.")

    elif choice == '4':
        if not tasks:
            print("No tasks to mark.")
        else:
            for index, task in enumerate(tasks, start=1):
                status = "✓" if task["done"] else " "
                print(f"{index}. [{status}] {task['title']}")

            mark = input("Enter the task number to mark complete: ")

            if mark.isdigit():
                markIndex = int(mark)
                if 1 <= markIndex <= len(tasks):
                    tasks[markIndex - 1]["done"] = True
                    save_tasks()
                    print("Task marked as complete!")
                else:
                    print("Out of range.")
            else:
                print("Invalid input.")
            save_tasks()
    

    elif choice == '5':
        if not tasks:
            print("No tasks to edit.")
        else:
            for index, task in enumerate(tasks, start=1):
                status = "✓" if task["done"] else " "
                print(f"{index}. [{status}] ({task['priority'].capitalize()}) {task['title']}")

            edit = input("Enter task number to edit: ")

            if edit.isdigit():
                editIndex = int(edit)
                if 1 <= editIndex <= len(tasks):
                    task = tasks[editIndex - 1]

                    newTitle = input("Enter new title (or press enter to keep same): ").strip()
                    if newTitle:
                        task["title"] = newTitle

                    newPriority = input("New priority (high/medium/low or enter to keep): ").lower()
                    if newPriority in ["high", "medium", "low"]:
                        task["priority"] = newPriority

                    save_tasks()
                    print("Task updated successfully!")
                else:
                    print("Out of range.")
            else:
                print("Invalid input.")

    elif choice == '6':
        completed = [task for task in tasks if task["done"]]

        if not completed:
            print("No completed tasks to delete.")
        else:
            confirm = input("Delete ALL completed tasks? (y/n): ").lower()

            if confirm == 'y':
                tasks = [task for task in tasks if not task["done"]]
                save_tasks()
                print("Completed tasks deleted.")
            else:
                print("Cancelled.")

                
    elif choice == '7' :
        print("Goodbye!")
        break
    else :
        print ("Invalid choice.")
