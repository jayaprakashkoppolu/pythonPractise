from Employee import Employees
from curd import CurdOPertaions 
class Display():
    def show(self):
        print("==== WELCOME TO EMPLOYEE MANAGEMENT SYSTEM =====")
        print(" 1: add Developer \n 2: add Manager \n 3: search Employee \n 4: view all employee \n 5: update salary \n 6: Delete Employee \n 7: change company name  \n 8: exit ")
ob=Display()
operations=CurdOPertaions()
emp=Employees()
try:
        while True:
            ob.show()
            user=int(input("choose your option : "))
            if (user==1):
                emp.AddDev(int(input("Enter the Emp_id : ")),input("Enter the Emp_Name : "),int(input("Enter the Emp_salary : ")),input("Entre the Emp_role : "))
            elif(user==2):
                emp.AddMan(int(input("Enter the Emp_id : ")),input("Enter the Emp_Name : "),int(input("Enter the Emp_salary : ")),input("Entre the Emp_role : "),int(input("Enter the team_size : ")))
            elif (user==7):
                emp.Change_company(input("Enter the company_name : "))
            elif (user==4):
                operations.viewAll()
            elif (user==3):
                operations.Search_emp()
            elif (user==5):
                operations.Update_salary()
            elif (user==6):
                operations.Delete_emp()
            elif (user==8):
                break
            else:
                continue
except ValueError as e:
    print('Error',e)
else :
    print('Program Excecuted sucessfull ')
finally :
    print('finished ')