class Employee:
    def __init__(self,name,base_salary):
        self.name=name
        self.base_salary=base_salary
    def calculate_salary(self):
        return self.base_salary
class Manager(Employee):
    def __init__(self, name, base_salary,bonus):
        super().__init__(name, base_salary)
        self.bonus=bonus
    def calculate_salary(self):
        return  self.base_salary+self.bonus
class Salesperson(Employee):
    def __init__(self,name,base_salary,commission_rate):
        super().__init__(name, base_salary)
        self.commission_rate=commission_rate
    def calculate_salary(self):
        commission=self.base_salary*self.commission_rate/100
        return self.base_salary+commission
employees=[
    Employee("Aman",30000),
    Manager("lin",50000,10000),
    Salesperson("Kam",25000,10)
]
total_payroll=0
for employee in employees:
    salary=employee.calculate_salary()
    print(employee.name,salary)
    total_payroll=total_payroll+salary
print("Total payroll:",total_payroll)