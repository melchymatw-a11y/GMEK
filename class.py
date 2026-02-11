class Student:
    def __init__(init, name, age, marks,grade):
        init.name = name
        init.age = age
        init.marks = marks
        init.grade = grade
    def calculate_grade(init,marks,grade):
        if marks >= 80:
            return "A"
        if marks >= 70:
            return "B"
        if marks >= 60:
            return "C"
        if marks >= 50:
            return "D"
        elif marks <= 50:
            return "Fail"
        else:
            return "Fail"

student1 = Student("John",23,70,"B")
student2 = Student("David", 19, 90,"A")
student3 = Student("Michael", 20, 90,"A")
def display_info(student1,student2,student3):
        print(student1.name, student1.age, student1.marks,student1.grade)
        print(student2.name, student2.age, student2.marks,student2.grade)
        print(student3.name, student3.age, student3.marks,student3.grade)
print(display_info(student1,student2,student3))

