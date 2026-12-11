import json
import os

class EmployeeManagementSystem:
    def __init__(self):
        self.employees=[]
        self.load_data()

    def save_data(self,data):
        try:
            with open("employees.json","w") as f:
              json.dump(data,f,indent=5)

        except OSError as e:
            print("file/OS error:",e)
        except TypeError:
            print("data formation is wrong")

    def load_data(self):
        try:
            with open('employees.json',"r") as f:
                self.employees=json.load(f)
                print(self.employees)
        except (FileNotFoundError,json.JSONcodError):
            print("something went wrong")
            


    def add_employee(self):
        try:
            with open("employees.json","a") as f:
             emp_id=int(input("enter employee id:"))
             for emp in self.employees:
                  if emp["id"]==emp_id:
                      print("Error: change id name its duplicate")
                      return

            new_emp={
                      "id":emp_id,
                      "name":input("enter employee name:"),
                      "department":input("enter employee department:"),
                      "salary":float(input("enter employee salary:"))
              }
            self.employees.append(new_emp)
            self.save_data(self.employees)
            print("employe added successfully")

        except ValueError as e:
            print("value error")

        except OSError as e:
            print("oserror:",e)

    def delete_employee(self):
        try:
            emp_id=int(input("enter employee id:"))
            for emp in self.employees:
                if emp["id"]==emp_id:
                    self.employees.remove(emp)
                    self.save_data(self.employees)
                    print("employee removed successfully")
                    return
            print("error! employee not found")
        except ValueError:
            print("error! please enter valid id")

    def search_employee(self):
        try:
            emp_id=int(input("enter employee id:"))
            for emp in self.employees:
                if emp["id"]==emp_id:
                    print("employee found")
                    print(f"id:{emp["id"]}")
                    print(f"name:{emp["name"]}")
                    print(f"department:{emp["department"]}")
                    print(f"salary:",{emp["salary"]})
                    return
            print("error! employee not found")
        except ValueError:
            print("plzz enter valid numeric id")

    def update_emp(self):
        try:
            emp_id=int(input("enter employee id:"))
            for emp in self.employees:
                if emp["id"]==emp_id:
                    print("what do you want to update")
                    print("1.name")
                    print("2.department")
                    print("3.salary")
                    choice=input("enter your choice:")
                    if choice=="1":
                        emp["name"]=input("enter new name")
                    elif choice=="2":
                        emp["department"]=input("enter new department")
                    elif choice=="3":
                        emp["salary"]=float(input("enter new salary"))
                    else:
                        print("invalid choice")

                    self.save_data(self.employees)
                    print("updated successfully")
                    return
            print("emloyee not found")
        except ValueError:
            print("enter valid id")

    def display_employee(self):
        print("all employees")
        for emp in self.employees:
            print("employee_id:",emp["id"])
            print("employee_name:",emp["name"])
            print("employee_department:",emp["department"])
            print("employee_salary:",emp["salary"])

e=EmployeeManagementSystem()
while True:
    print("==================EMPLOYEE MANAGEMENT SYSTEM========================")
    print("1.display employee")
    print("2.add employee")
    print("3.search employee")
    print("4.update employeee")
    print("5.delete employee")
    print("6.exit")

    choice=input("enter your choice")
    if choice=="1":
        e.display_employee()
    elif choice=="2":
        e.add_employee()
    elif choice=="3":
        e.search_employee()
    elif choice=="4":
        e.update_emp()
    elif choice=="5":
        e.delete_employee()
    elif choice=="6":
        print("exit program")
        break
    else:
        print("invalid choice")



        
    


 
      


             





        
  