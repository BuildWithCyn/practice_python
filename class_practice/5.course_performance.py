# question 5: Create a class named Student with attributes name, rollnumber, course_name, assignment_marks, exam_marks, quiz_marks, and practical_marks. Implement methods to calculate the total marks, percentage, and result (pass/fail) based on the marks obtained. Create instances of the Student class and display their details along with the calculated percentage and result.

       
class Student:
    def __init__(self,name, rollnumber, course_name, assignment_marks, exam_marks,quiz_marks,practical_marks):
        self.name = name
        self.rollnumber = rollnumber
        self.course_name = course_name
        self.assignment_marks = assignment_marks
        self.exam_marks = exam_marks
        self.quiz_marks = quiz_marks
        self.practical_marks = practical_marks
        
    def print_student_details(self):
        print("Name:", self.name)
        print("Roll Number:", self.rollnumber)
        print("Course Name:", self.course_name)
        print("Assignment Marks:", self.assignment_marks)
        print("Exam Marks:", self.exam_marks)
        print("Quiz Marks:", self.quiz_marks)
        print("Practical Marks:", self.practical_marks)

    def percentage(self):
        total_marks = self.assignment_marks + self.exam_marks + self.quiz_marks + self.practical_marks
        return (total_marks / 200) * 100

    def result(self):
        if self.percentage() >= 85:
            return "Excellent"
        elif self.percentage() >= 70:
            return "Good"
        elif self.percentage() >= 40:
            return "Needs Improvement"
        else:
            return "Fail"
        
marks1 = Student("John", 101, "Python", 20, 50, 10, 15)
marks1.print_student_details()

print("Percentage:", marks1.percentage(), "%")
print("Result:", marks1.result())
