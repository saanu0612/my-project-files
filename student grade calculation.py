#student grade calculation
class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll


class Subject:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


class GradeCalculator:
    def calculate_grade(self, avg):
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 50:
            return "C"
        else:
            return "F"


class ReportCard:
    def __init__(self, student, subjects):
        self.student = student
        self.subjects = subjects

    def show_report(self):
        total = 0

        print("\n--- Report Card ---")
        print("Name :", self.student.name)
        print("Roll :", self.student.roll)

        for s in self.subjects:
            print(s.name, ":", s.marks)
            total += s.marks

        avg = total / len(self.subjects)

        grade = GradeCalculator().calculate_grade(avg)

        print("Average :", avg)
        print("Grade   :", grade)


name = input("Enter student name: ")
roll = input("Enter roll number: ")

student = Student(name, roll)

n = int(input("Enter number of subjects: "))

subjects = []

for i in range(n):
    sub_name = input("Enter subject name: ")
    marks = float(input("Enter marks: "))
    subjects.append(Subject(sub_name, marks))

report = ReportCard(student, subjects)
report.show_report()