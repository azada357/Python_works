from employee_Payment import Employee
from bonus_employee import BonusEmployee
my_employee = BonusEmployee("Azada", 10, 100, 200)
my_employee.introduce()
my_employee.calculate_pay()

employee1 = Employee("Mina", 10, 100)
employee1.introduce()
employee1.calculate_pay()


employee2 = BonusEmployee("Ahmad", 10, 100, 200)
employee2.introduce()
employee2.calculate_pay()

employee3 = BonusEmployee("Laila", 8, 100, 0)
employee3.introduce()
employee3.calculate_pay()
#Output
# C:\Users\jafar\PycharmProjects\Python_works\A08_objectModel\.venv\Scripts\python.exe C:\Users\jafar\PycharmProjects\Python_works\A08_objectModel\Assignment_A09\main.py
# My name is Azada.
# Azada has charged 1200 AFG today.
# My name is Mina.
# 1000
# My name is Ahmad.
# Ahmad has charged 1200 AFG today.
# My name is Laila.
# Laila has charged 800 AFG today.
#
# Process finished with exit code 0
# READ ME
# I have created one parent class called Employee and a child class called employee bonus both has attribute like name,
# hourly_worked, hourly_rate but bonus is only for the BonusEmployss class also the class bonus employee have  changed
# the methood calculate pay abd it adds bonus too