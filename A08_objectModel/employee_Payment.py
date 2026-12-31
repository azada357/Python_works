#Inheritance
#Task 1: created the parent class
class Employee:
    def __init__(self, name, hours_worked, hourly_rate):
        self.name = name
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate
    def introduce(self):
        print(f"My name is {self.name}.")

    def calculate_pay(self):
        pay= self.hours_worked * self.hourly_rate
        print(pay)
