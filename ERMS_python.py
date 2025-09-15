import json
import os

FILE = "erms.json"
if not os.path.exists(FILE):
    with open(FILE,"w") as f:
        json.dump([],f)

def load_data():
    if os.path.getsize(FILE) == 0:
        return []
    with open(FILE,"r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE,"w") as f:
        json.dump(data,f,indent=4)
    
def add_emp():
    employes = load_data()
    emp_id = input("Enter Employee ID : ")
    emp_name = input("Enter Employee Name : ")
    emp_age = input("Enter Age : ")
    emp_dept = input("Enter Department : ")
    emp_sal = input("Enter Salary : ")

    emp = {
        "id" : emp_id,
        "name" : emp_name,
        "age" : emp_age,
        "dept" : emp_dept,
        'salary' : emp_sal
    }
    employes.append(emp)
    save_data(employes)
    print(" ✅ Employee Added Successfully")

def view_emp():
    employes = load_data()

    if not employes:
        print(" ❌ Employee Not Found")
    
    for emp in employes:
        print(f"ID : {emp['id']} , Name : {emp['name']} , Age : {emp['age']} , Dept : {emp['dept']} , Salary : {emp['salary']}")
        print()

def search_emp():
    employes = load_data()

    emp_id = input("Enter Employee ID to search : ")
    for emp in employes:
        if emp['id'] == emp_id:
            print(f" ✅ Employee Found {emp}") 
        else:
            print(" ❌ Employee Not Found ")

def update_emp():
    employes = load_data()

    emp_id = input("Enter Employee ID to Update : ")

    for emp in employes:
        if emp['id'] == emp_id:
            emp['name'] = input("Enter New Name : ")
            emp['age'] = input("Enter New Age : ")
            emp['dept'] = input("Enter New Department : ")
            emp['salary'] = input("Enter New Salary : ")
            print(f" ✅ Employee {emp_id} Updated Succesfully ")
            save_data(employes)
        else:
            print(" ❌ Employee Not Found ")

def delete_emp():
    employes = load_data()
    emp_id = input("Enter Employee ID to delete : ")
    for emp in employes:
        if emp['id'] == emp_id:
            employes.remove(emp)
            save_data(employes)
            print(f" ✅ Employee {emp_id} deleted Successfully ")
        else:
            print(" ❌ Employee Not Found ")
 
while True:
    print(" ============= Employee Record Management System =============")
    print("1.Add Employee")
    print("2.View Employee")
    print("3.Search Employee")
    print("4.Update Employee")
    print("5.Delete Employee")
    print("6.Exit")
    print()
    user_choice = int(input("Enter your Choice : "))

    if user_choice == 1:
        add_emp()
    elif user_choice == 2:
        view_emp()
    elif user_choice == 3:
        search_emp()
    elif user_choice == 4:
        update_emp()
    elif user_choice == 5:
        delete_emp()
    elif user_choice == 6:
        print("Exited Thank You 😇")
        break
    else:
        print(" ⚠️ Invalid Choice \n Please try Again🤦")