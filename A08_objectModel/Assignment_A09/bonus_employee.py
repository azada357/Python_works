from employee_Payment import Employee
class BonusEmployee(Employee):
    def __init__(self,name,hourly_worked, hourly_rate, bonus):
        super().__init__(name,hourly_worked,hourly_rate)
        self.bonus = bonus
    def increase_bonus(self):
        print(f"My name is {self.name}")
    def calculate_pay(self):
        pay = self.hours_worked * self.hourly_rate
        pay = self.bonus + pay
        print(f"{self.name} has charged {pay} AFG today.")