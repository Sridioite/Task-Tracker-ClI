Tasks = []
done_task= []
not_done_task=[]
in_progress_task=[]
def add_Task(title):
    task = {
        id : 1,
        "title" : title,
        "status" : "todo"

    }
    Tasks.append(task)

def update_Task(number):
       if number == Tasks[id]:
              a= int(input("What do u want to update \n 1. Title \n 2. Status \n"))
              match a:
                     case 1:
                            Tasks["title"]= input("Enter the Updated title:\n")
                     case 2:
                            Tasks["status"]= input("Enter the updated Status :\n")
 
def display_Task():
       for task in Tasks:
            print(task)
 
def done_Task():
       for task in done_task:
            print(task)

 
def not_done_Task():
       for task in not_done_task:
            print(task)

def in_progress_Task():
       for task in in_progress_task:
              print(task)

def delete_Task(number):
        if number == Tasks[id]:
              del Tasks[id]
        
        else:
              print("the task is not in the list ")
              
       
       
       
def code():
        status_code= int(input("1. add task\n 2. update Task \n 3. delete task \n 4. display tasks \n 5. done task \n 6. not done task \n 7. in progress task"))  
        return status_code

def atasks(statuscode):
        match statuscode:
            case 1: 
                    title= input("the task title:")
                    add_Task(title)
            case 2:
                    number = int(input("what task u want to updated enter its id:\n"))
                    update_Task(number)
            case 3: 
                    number2 = int(input("what task u want to updated enter its id:\n"))
                    delete_Task(number2)
            case 4:
                    display_Task()
            case 5:
                    done_Task()
            case 6:
                    not_done_Task()
            case 7: 
                    in_progress_Task()
            case _: 
                    return "have a nice day"
       
def main():
    a= code()
    atasks(a)



  

main()
