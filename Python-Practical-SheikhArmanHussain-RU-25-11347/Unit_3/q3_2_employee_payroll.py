class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"[{self.emp_id}] {self.name} ({self.department}) - Salary: Rs. {self.calculate_salary():.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor

employees = [
    FullTimeEmployee("E101", "Amit Sharma", "CSE", 50000, 10000, 5000, 8000),
    PartTimeEmployee("E102", "Neha Verma", "Maths", 600, 40),
    Intern("E103", "Rohan Das", "AI Lab", 15000, 0.9),
]

print("--- Monthly Payroll Report ---")
total = 0
for emp in employees:
    emp.display_info()
    total += emp.calculate_salary()

print(f"Total Monthly Expenditure: Rs. {total:.2f}")
