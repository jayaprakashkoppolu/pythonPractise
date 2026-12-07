import json
class Employees():
    def __init__(self):
        pass
    company_name='google'
    @classmethod
    def Change_company(cls,name):
        cls.company_name=name
        print("Company name changed sucessfully \n \n \n")
    def AddDev(self,id,name,salary,role):
        with open('Data.json','r') as file :
            Data=json.load(file)
        data={}
        data['name']=name
        data['salary']=salary
        data['role']=role
        data['companey']=self.company_name
        Data[id]=data
        with open('Data.json','w')as file :
            json.dump(Data,file,indent=4)
        print('=====Added sucessfull======\n \n \n')
    
    def AddMan(self,id,name,salary,role,Team):
        with open('Data.json','r') as file :
            Data=json.load(file)
            data={}
            data['name']=name
            data['salary']=salary
            data['role']=role
            data['team']=Team
            data['companey']=self.company_name
            Data[id]=data
        with open('Data.json','w')as file :
            json.dump(Data,file,indent=4)
        print('=====Added sucessfull====== \n \n \n ')
    


