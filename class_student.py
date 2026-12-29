class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll:", self.roll)
        print("Marks:", self.marks)
        print("Average:", sum(self.marks) / len(self.marks))

s = Student("Rahul", 101, [80, 85, 90])
s.display()