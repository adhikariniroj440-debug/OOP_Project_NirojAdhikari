
from person import Person
from student import Student
from grading_system import  GradingSystem
try:

    print("====== Student Grading System ======")

   
    name = input("Enter Student Name : ")
    student_id = input("Enter Student ID : ")

  
    student = GradingSystem(name, student_id)

   
    student.menu()

except Exception as e:

    print("Unexpected Error :", e)

    