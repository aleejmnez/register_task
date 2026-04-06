from process import register_task, show_tasks, search_task, update_task, delete_task #from files process import the funcionts


def menu(): #funtion to uyser interface logic
    validate = True #variable to control the menu loop
    inventory = [] #list empty to save the information in the inventory
    while validate:
        print("----------------")
        print("Welcome to menu of task management")
        print("----------------")
        print("1- Register new task")
        print("2- Show task added")
        print("3- Search task")
        print("4- Update task")
        print("5- Delete task")
        print("6- Exit")
        
        option = input("Please choose an option: ") 
        if option == "1":
            register_task(inventory)
        
        elif option == "2":
            show_tasks(inventory)

        elif option == "3":
            search_task(inventory)

        elif option == "4":
            update_task(inventory)
        
        elif option == "5":
            delete_task(inventory)

        elif option == "6":
            print("Exit the system. Thank for using it")
            validate = False
        else:
            print("Invalid option, please choose a number from 1 to 9.")     
            