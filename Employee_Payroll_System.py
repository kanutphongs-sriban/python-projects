class Employee:
    def __init__(self, name):
        self.name = name

    def calculate_pay(self):
        raise NotImplementedError("Subclasses must implement calculate_pay.")

class SalariedEmployee(Employee):
    def __init__(self, name, monthly_salary):
        super().__init__(name)
        self.monthly_salary = monthly_salary

    def calculate_pay(self):
        return self.monthly_salary

class HourlyEmployee(Employee):
    def __init__(self, name, hourly_rate, hours_worked):
        super().__init__(name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_pay(self):
        return self.hourly_rate * self.hours_worked

employees = [
    SalariedEmployee("Alice", 5000),
    HourlyEmployee("Bob", 25, 160),
]

# Loop through and call the same method on each
for emp in employees:
    print(f"{emp.name}'s pay: ${emp.calculate_pay()}")    