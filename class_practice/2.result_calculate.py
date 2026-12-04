# question 2: Create a class named Student with attributes python, math, and dsa. Implement methods to calculate the total marks, percentage, and result (pass/fail) based on the marks obtained. Create instances of the Student class and display their details along with the calculated percentage and result.
    
class Student:
    def __init__(self, python, math, dsa):
        self.python = python
        self.math = math
        self.dsa = dsa

    def display(self):
        print("DSA:", self.dsa)
        print("Math:", self.math)
        print("Python:", self.python)

    def total(self):
        return self.dsa + self.math + self.python

    def percentage(self, total_marks):
        return self.total() / total_marks.total() * 100


total_marks = Student(100, 100, 100)
obtained_marks1 = Student(90, 80, 70)



def result(self,total_marks):
        if self.percentage(total_marks) >= 40:
            return "Pass"
        else:
            return "Fail"


    
obtained_marks1.display()

print("Percentage:", obtained_marks1.percentage(total_marks),"%")
print("Result:", result(obtained_marks1,total_marks))
