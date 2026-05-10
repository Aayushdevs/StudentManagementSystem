#students management system into function code
# features
# add
# view
# search
# delete
# update
# topper
# save
# load 
import json

students = {}
password = "12345678"

def add_students():
    
    while True:
        name = input("enter Name: or e to exit: ")
        if name == "e":
            break
        
        if name in students:
                print("Already exist")
                continue
        
        try:
            marks = int(input("enter Marks: "))

            if 0 <= marks <= 100:
                
                print("Added", name)
                students[name] = marks
                save_data()

            else:
                print("invalid input")
                print("enter marks between 0 to 100 only")
                continue
        
           
           
        except ValueError:
            print("Numbers only")
                     
   

def view_students():

    if students:
        print("---------------------------")
        for k,v in students.items():
            print(k, "=", v)
        print("Total students =", len(students))
        print("---------------------------")
        save_data()

    else:
        print("No Students Available")   


def search_students():
    if students:
        name = input("enter students name: ")
        if name in students:
            print(name, "=", students[name])

        else:
            print("Student not found")

    else:
        print("No students available")

def delete_students():
    if students:
        name = input("enter student name: ")

        if name in students:
            del students[name]
            print("deleted successfully")
            save_data()

        else:
            print ("student not found")        
    else:   
        print("No students available")

    

def update_students():
    if students:
        name = input("enter student name: ")

        if name in students:
            new_marks = input("enter new marks: ")
            students[name] = new_marks

            print("Updated successfully")
            print("New marks =",name, "=", new_marks)
            save_data()

        else:
            print("student not found ")

    else:
        print("student not available")  

   

def topper_student():
    
    highest = max(students.values())

    for k,v in students.items():
        if v == highest:
            print("topper =", k, "=", v) 

def rank_student():
    rank = 1
    if students:
        rank_list = sorted(set(students.values()), reverse=True)
                
        print("---------------------------------")
        

        for values in rank_list:
            for name, marks in students.items():
                if marks == values:
                    print(f"{rank}. {name} = {marks}")
            
            rank += 1
    else:
        print("No students availabe")    

def save_data():
    with open("students.json", "w") as file:
        json.dump(data, file)

def load_data():
    global students , password

    try:
        with open("students.json", "r") as file:
            data = json.load(file)

        students = data["students"]
        password = data["password"]

    except FileNotFoundError:
        

        data = {
            "students": students,
            "password": password
        }


def change_password():
    global password
    new_check = input("enter password: ")
    
    if new_check == password:
        
        new_password = input("enter new password: ")
        confirm_pass = input("confirm new password: ")
        
        if new_password != confirm_pass:
            print("password not matching:")
            return
        
        password = new_password
        data["password"] = password
        save_data()
        print("Password updated")


    else:
        print("wrong password-")
        return        

load_data()

data = {
    "students": students,
    "password": password
}


tries = 0
max_attempts = 3


while tries < max_attempts:
    pass_code = input("enter password: only 3 attempts: ")
    print("Hint = 1 to 8")
    
    tries += 1
    print("tries no =", tries)

    if pass_code == password:
        while True:
            print("Menu")
            print(">> 1 for add students data ")
            print(">> 2 for view students data")
            print(">> 3 for search student by name")
            print(">> 4 for delete student data")
            print(">> 5 for update student marks")
            print(">> 6 for topper ")
            print(">> 7 for rank")
            print(">> 8 for change password")
            print(">> 9 for save data")
            print(">> 10 for exit")

            choice = input("enter choice: ")

            if choice == "1":
                add_students()

            elif choice == "2":
                view_students()
        
            elif choice == "3":
                search_students()

            elif choice == "4":
                delete_students()


            elif choice == "5":
                update_students()
        

            elif choice == "6":
                topper_student()      

            elif choice == "7":
                rank_student()

            elif choice == "8":
                change_password()

            elif choice == "9":
                save_data()
                print("data saved-")

            elif choice == "10":
                print("Thank you")
                break

            else:
                print("invalid value entered") 

        break        

    else:
        print("wrong password")
        continue  


if tries == max_attempts: 
    print("assen denied")
       
