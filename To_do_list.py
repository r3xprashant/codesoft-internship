import json as js
to_do_list=[]
print("What you want to do?\n1.Add tasks\n2.View tasks\n3.Update tasks\n4.Delete tasks\n5.Exit")
choice=int(input("Enter your choice: "))
if choice==1:
    task=int(input("How many tasks you want to add? "))
    while(task>0):
        k=input("Enter your task: ")
        to_do_list.append(k)
        task=task-1
    with open("to_do_list.json","w") as file:
        js.dump(to_do_list, file,indent=4)
elif choice==2:
    with open("to_do_list.json","r") as file:
     r=js.load(file)
     print(r)
elif choice==3:
   k=input("Enter the task you want to update: ")
   r=input("Enter the new task: ")
   with open("to_do_list.json","r") as file:
         update_list=js.load(file)
   for i in range(len(update_list)):
       if update_list[i]==k:
              update_list[i]=r
              break
   with open("to_do_list.json","w") as file:
         js.dump(update_list, file, indent=4)
elif choice==4:
    k=input("Enter the task you want to delete: ")
    with open("to_do_list.json","r") as file:
        delete_list=js.load(file)
    for i in range(len(delete_list)):
        if delete_list[i]==k:
            delete_list.pop(i)
            break
    with open("to_do_list.json","w") as file:
        js.dump(delete_list, file, indent=4)    
print("Thankyou for using the To-Do List application!")
