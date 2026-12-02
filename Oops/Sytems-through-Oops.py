#System through Oops:

#Employee details checker
# class Totalsalary:
#     def __init__(self,name,department,salary,bonus):
#         self.name=name
#         self.department=department
#         self.salary=int(salary)
#         self.bonus=int(bonus)
#     def calculate_total_salary(self):
#         print(f'Total salary= {self.salary+self.bonus}')
#     def details(self):
#         print(f'Name= {self.name}')
#         print(f'Department= {self.department}')        
# Asif=Totalsalary('Asif Bhat','ILS class',45000,5000)
# Asif.calculate_total_salary()
# Asif.details()

#Task Marks calculator without args
class Markscalculator:
    def __init__(self,marks,name,roll_number,address):
        self.marks=int(marks)
        self.name=name
        self.roll_number=int(roll_number)
        self.address=address
    def all_details(self):
        print(f'Total marks= {self.marks}')
        print(f'Name= {self.name}')
        print(f'Roll no.= {self.roll_number}')    
        print(f'Address= {self.address}')
Ciyan=Markscalculator(70+75+86+94+57,'Ciyan',10001,'Srinagar')
Ciyan.all_details()         
#Task Marks calculator with args
