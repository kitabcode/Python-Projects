class PythonDeveloper:
    def work(self):
        print("Develops applications using Python")


class JavaDeveloper:
    def work(self):
        print("Develops applications using Java")


class DataAnalyst:
    def work(self):
        print("Analyzes and interprets data")


employees = [
    PythonDeveloper(),
    JavaDeveloper(),
    DataAnalyst()
]

for employee in employees:
    employee.work()
