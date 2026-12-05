def new_Task(task):
    try:
        with open ("Tasks.txt" , "w") as f:
            f.write(task)
            f.write("\n")
            print("File Created!")
            print("New Task Added Successfully!")
    except ValueError:
        print ("Writing Error! Try Again")
def insert_Task(task):
    try:
        with open ("Tasks.txt" , "a") as f:
            f.write(task)
            f.write("\n")
            print("New Task Added Successfully!")
    except FileNotFoundError:
        new_task(task)
def show_Task():
    try:
        with open("Tasks.txt", "r") as f:
            content=f.read()
            print("All Tasks:")
            print(content)
    except FileNotFoundError:
        print("File Not Found, Enter a Task First!")

stat=""
while stat!="z" :
    print("Press z To Exit")
    stat = input("Enter New Task: ")
    if stat == "z":
        break
    elif stat =="":
        show_Task()
    else:
        insert_Task(stat)

        




