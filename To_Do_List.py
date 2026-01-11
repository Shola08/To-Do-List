
tasks = []
userTask = ''

while True :
    print("\n --- TO DO LIST ---")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Remove a task")
    print("4. Quit")

    choice = input("\nChoose an option (1-4): \n")

    if choice == '1' :
        if tasks == [] :
            print("You have no uncompleted tasks.")
        else :
            for index, singleTask in enumerate(tasks, start=1) :
                print(f"{index}: {singleTask}")
            input('')

    elif choice == '2' :
        while True :
            userInput= input("Enter your task(s), (Type done when finished)\n").capitalize()
            if userInput == 'Done' :
                break
            else :
                tasks.append(userInput)

    elif choice == '3' :
        pass
       
    elif choice == '4' :
        print("Goodbye!")
        break
    else :
        print ("Invalid choice.")
