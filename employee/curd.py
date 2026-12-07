import json
class CurdOPertaions():
    def __init__(self):
        pass
    def viewAll(self):
        with open('Data.json','r') as file :
            Data=json.load(file)
        for a in Data.items():
            print(a)
        print('\n \n')
    def Search_emp(self):
        with open('Data.json','r') as file :
            Data=json.load(file)
        user_id=int(input("Enter the Emp_id : "))
        for a ,b  in Data.items():
            if (a==str(user_id)):
                print('\n \n emp_id',a)
                for A in b.items():
                    print(A)
                print('\n \n ')
    def Update_salary(self):
        with open('Data.json','r') as file :
            Data=json.load(file)
        user_id=int(input("Enter the Emp_id : "))
        Status=''
        for a ,b  in Data.items():
            if (a==str(user_id)):
                sal=int(input("Enter the Emp_salary : "))
                b['salary']=sal
                print("====== Updated Sucessfull =====")
                Status='Found'
        if (Status=='Found'):
            pass
        else:
            print("=== Id not Found ====")
        with open('Data.json','w') as file :
            json.dump(Data,file,indent=4)
    def Delete_emp(self):
        with open('Data.json','r') as file :
            Data=json.load(file)
        user_id=(input("Enter the Emp_id : "))
        if (str(user_id) in Data):
            Data.pop(user_id)
            with open('Data.json','w') as file :
                json.dump(Data,file,indent=4)
            print('\n===== Deleted Sucessfull =====\n')
        else:
            print("\n====Id not Found =====\n")


        


    


