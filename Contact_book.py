data=[
    ["Satish",8957332456,"satish.21.buv@gmail.com","Varanasi"],
    ["Aakshant",8957332456,"satish.21.buv@gmail.com","Varanasi"],
    ["Prashant",8957332456,"satish.21.buv@gmail.com","Varanasi"]
    ]
user_input=int(input("What you want to do?\n1.Add Contact\n2.View Contact List\n3.Search Contact\n4.Update Contact\n5.Delete Contact\nChose any one: "))
if(user_input==1):
    name=input("Enter Name: ")
    phone_number=int(input("Enter Phone no.: "))
    email=input("Enter email adress: ")
    address=input("Enter address: ")
    list=[name,phone_number,email,address]
    data.append(list)
elif(user_input==2):
    for i in data:
        print(i)
elif(user_input==3):
    search_input=int(input("How you want to search?\n1.Name\n2.Phone Number\nChose any one: "))
    if(search_input==1):
        name=input("Enter Name: ")
        for row in data:
            if(row[0]==name):
                print(row)
                break
            else:
                print("Record not found")
                break
    elif(search_input==2):
        phone_no=int(input("Enter Phone Number: "))
        for row in data:
            if(row[1]==phone_no):
                print(row)
                break
            else:
                print("Record not found")
                break
elif(user_input==4):
    name=input("Enter the name you want to update: ")
    for row in data:
        if(row[0]==name):
            print("Current Records:\n",row)
            new_number=int(input("Enter new Phone Number: "))
            new_email=input("Enter new Email: ")
            new_address=input("Enter new Address: ")
            row[1]=new_number
            row[2]=new_email
            row[3]=new_address
            print("Record Updated:",row)
            break
        else:
            print("Record not found")
elif(user_input==5):
    name=input("Enter the name you want to delete: ")
    for row in data:
        if (row[0] == name):
            data.remove(row)
            break
        else:
            print("Record not found")
    print("Updated records:")
    print(data)
        

    