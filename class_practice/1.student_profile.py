# question 1: Create a class named Student with attributes name, course, rollnumber, and brunch. Implement methods to display the student details. Create instances of the Student class and display their details.

class Student:
    def __init__(self, name, course, rollnumber,brunch):
        self.name = name
        self.course = course
        self.rollnumber = rollnumber
        self.brunch = brunch

    def display(self):
        print("Name:", self.name)
        print("Course:", self.course)
        print("Roll Number:", self.rollnumber)
        print("Brunch:", self.brunch)
        
        print()

s1 = Student("chinmay", "python", 123, "A")
s2 = Student("rahul", "java", 456, "B")
s3 = Student("soumajit", "c++", 789, "C")

s1.display()
s2.display()
s3.display()
