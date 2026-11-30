class Student:
    def __init__(self, name, department, marks):
        self.name = name
        self.department = department
        self.marks = marks

    def display_details(self):
        print("Name:", self.name)
        print("Department:", self.department)
        print("Marks:", self.marks)

student1 = Student("Pavana", "AI & ML", 95)
student1.display_details()
