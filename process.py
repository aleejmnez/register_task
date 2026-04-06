from validations import validate_input_title, validate_input_description, validate_input_priority, validate_id,ask_number_postive, validate_input_status
#from files validation import validation of the process

#function to register the characteristics of the task (Id, title, description, priority, status)
def register_task(inventory): 
    id = ask_number_postive()
    
    while not validate_id(id, inventory): #while not control the variable of id is no repet 
        print(f"ERROR: The id '{id}' already exists in the system. Please enter a different id.")
        id = ask_number_postive() #function to control the number input only positve not negatives (-1)

    Title=validate_input_title()
    Description = validate_input_description()
    Priority = validate_input_priority()
    Status = validate_input_status()

    register = {       #dictionary of the register task
        "Title": Title, 
        "Id": id,
        "Description": Description,
        "Priority": Priority,
        "Status": Status,
        
    }    

    inventory.append(register) #save the information input in the dictionary in list


def show_tasks(inventory): #function to show the task added
    if not inventory: #if not infomation in inventory. Print information empty 
        print ("Information empty. Please add information of the task first")
        return
    

    for register in inventory: #The for loop searches for all information of the task added

        print("-------------Show task added-------------------------") 
        print(f"The Title of the task is: {register['Title']}") #key-valuer of the dictionary
        print(f"The Id of the task is: {register['Id']}")
        print(f"The Description of the task is: {register['Description']}")
        print(f"The Priority of the task is: {register['Priority']}")
        print(f"The Status of the task is: {register['Status']}")
        print("-----------------------------------------------------")       

def search_task(inventory): #function to search the task with id input 
    found = False
    if not inventory:#if not infomation in inventory. Print information empty 
        print("Information empty. Add the information of the task first .") 
        return

    query = int(input("Enter the id of the task: "))#query is the key to search, in the case is the id of the task
    if query == "": #if the user input " " information cannot be empty
        print("Search query cannot be empty.")
        return

    for register in inventory:
        if register['Id'] == query: #if the register the id input is found the for finds the information  
            found = True
            print("---------Search information of the task-------------")
            print(f"The Title of the task is: {register['Title']}") #key-valuer of the dictionary
            print(f"The Id of the task is: {register['Id']}")
            print(f"The Description of the task is: {register['Description']}")
            print(f"The Priority of the task is: {register['Priority']}")
            print(f"The status of the task is: {register['Status']}")
            print("-----------------------------------------------------")

    if not found: #if not found the information print ("Not information found with id")
        print(f"Not information found with id '{query}'.")

def update_task(inventory): #function to update the task with the new information to added
    found = False
    if not inventory: #if not infomation in inventory. Print information empty 
        print("Information empty. Add the information of the task .")
        return

    query = int(input("Enter the id of the task to update: "))#query is key of to search in this case is the id of the task to updated
    if query == "": #if the user input " " information cannot be empty
        print("Search query cannot be empty.") #the information cannot be empty 
        return

    for register in inventory:
        if register['Id'] == query: #for used the query to search the id in the inventory to update
            found = True #if found the id show the information
            print("---------Update information of the task-----------")
            print(f"The Title of the task is: {register['Title']}") #key-valuer of the dictionary
            print(f"The Id of the task is: {register['Id']}")
            print(f"The Description of the task is: {register['Description']}")
            print(f"The Priority of the task is: {register['Priority']}")
            print(f"The Status of the task is: {register['Status']}")
            print("-----------------------------------------------------")
                
            print("\nWhat do you want to update of the task ?") #option to choose the information update about the task 
            print("1- Title")
            print("2- Description")
            print("3- Priority")
            print("4- Status")
            
            option = input("Please choose an option 1-4: ") #only choose only 1-4
                
            if option == "1":
                    register['Title'] = validate_input_title() #key - valuer of the dictionary and validations
                    print("Title of the task updated successfully.")
                    
            elif option == "2":
                    register['Description'] = validate_input_description()#key - valuer of the dictionary and validations
                    print("Description of the task updated successfully.")

            elif option == "3":
                register ['Priority'] = validate_input_priority()#key - valuer of the dictionary and validations
                print("Priority of the task updated successfully")

            elif option == "4":
                register ['Status']#key - valuer of the dictionary and validations
                print("Status of the task updated sucessfully")    
                    
            else:
                    print("Invalid option. try again") 
                
            print("----------------UPDATED INFORMATION----------------") #show the information updated
            print(f"Updated Title task: {register['Title']}") #key-valuer of the dictionary
            print(f"Update Description task: {register['Description']}")
            print(f"Update Priority task: {register['Priority']}")
            print(f"Updated status task: {register['Status']}")
            print("---------------------------------------------------")
            return

    if not found: #not found the information
        print(f"Not found the id of the task'{query}'.")

def delete_task(inventory): #function to delete a task from the inventory
    found = False
    try:
        if not inventory: #is not have information display print "Information empty"
            print("Information empty. Add information first.")
            return

        query = int(input("Enter the Id of the task to delete: ")) #query is key to search the id input to delete
        if query == "":
            print("The information cannot be empty.")
            return

        for register in inventory: # in case the id found, delete information of the dictionary used the function inventory.remove(register)
            if register['Id'] == query:
                found = True
                inventory.remove(register)
                print(f"The information '{query}' deleted successfully.") #case succesfully display print ("The information deleted succesfully")
                return
    except KeyboardInterrupt:  #in case input control c      
        if not found: # not found the information print ("Not found the information")
            print(f"No found the information '{query}'.") 