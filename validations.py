#validations of the process

#definition of positive number 
#this function control that numbers less than 0 are no placed. 
def ask_number_postive(): 
    validate = True
    while validate:
        try:
            id = int(input("Add the ID of the task: ")) #user input only number postives
            if id > 0:
                validate = False
            else:
                print("Error: Negative numbers are not allowed. Please try again. ")
        except ValueError:
            print("Error: Please enter a valid id of the task.")

    return id

#definition of empty string. 
#this function control that the user not input empty string

def validate_input_title(): #function to validate the title of the task
    user_input = input("Enter the title of the task: ").strip()
    if not user_input: #if the user enter empty string, print error 
        print("ERROR: the title of the task cannot be empty. Please enter a valid title of the task.")
        return validate_input_title()
    elif not user_input.replace(" ", "").isalpha(): #only alphabetic characters
        print("ERROR: The title of the task can only contain letters. Please enter a valid title.")
        return validate_input_title()
    else:
        return user_input


def validate_input_description(): #function to validate the description of the task
    user_input = input("Enter the description of the task: ").strip()
    if not user_input: 
        print("ERROR: the description of the task cannot be empty. Please enter a valid title of the task.")
        return validate_input_description()
    elif not user_input.replace(" ", "").isalpha(): #if the user enter empty string, print error  #only alphabetic characters
        print("ERROR: The description of the task can only contain letters. Please enter a valid title.")
        return validate_input_description()
    else:
        return user_input



def validate_id(id, inventory): #function to validate the id of the task
    for register in inventory: #for to check if the id already exists in the inventory, if exists print error
        if register['Id'] == id:
            print(f"ERROR: The id '{id}' already exists in the inventory. Please enter a different id.")
            return False
    return True



def validate_input_priority(): #function to input the priority task
    user_input = input("Enter the priority of the task: Options High, medium or Low: ").strip()
    if not user_input: 
        print("ERROR: the description of the task cannot be empty. Please enter a valid title of the task.")
        return validate_input_priority()
    elif not user_input.replace(" ", "").isalpha(): #if the user enter empty string, print error  #only alphabetic characters
        print("ERROR: The description of the task can only contain letters. Please enter a valid title.")
        return validate_input_priority()
    else:
        return user_input
    
    
    

def validate_input_status(): #function to validate  input the priority task
    user_input = input("Enter the status of the task: ").strip()
    if not user_input: #if the user enter empty string, print error 
        print("ERROR: the status of the task cannot be empty. Please enter a valid title of the task.")
        return validate_input_status()
    elif not user_input.replace(" ", "").isalpha(): #only alphabetic characters
        print("ERROR: The status of the task can only contain letters. Please enter a valid title.")
        return validate_input_status()
    else:
        return user_input               
                