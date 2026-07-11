from person import Person
class Student(Person):

   
    def __init__(self, name, student_id):
        super().__init__(name, student_id)

        # Private variable (Encapsulation)
        self.__subjects = {}

   
    def add_subject(self, subject, marks):

       
        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100.")

        self.__subjects[subject] = marks

    def grade_point(self, marks):

        if marks >= 90:
            return 4.0
        elif marks >= 80:
            return 3.7
        elif marks >= 70:
            return 3.3
        elif marks >= 60:
            return 3.0
        elif marks >= 50:
            return 2.7
        elif marks >= 40:
            return 2.0
        else:
            return 0.0

   
    def calculate_cgpa(self):

        if len(self.__subjects) == 0:
            return 0

        total = 0

        for marks in self.__subjects.values():
            total += self.grade_point(marks)

        cgpa = total / len(self.__subjects)

        return round(cgpa, 2)

    
    def generate_report(self):

        print("\n========== STUDENT REPORT ==========")
        print("Student Name :", self.name)
        print("Student ID   :", self.student_id)
        print("------------------------------------")

        for subject, marks in self.__subjects.items():
            print(subject)
            print("Marks :", marks)
            print("Grade Point :", self.grade_point(marks))
            print()

        print("------------------------------------")
        print("CGPA :", self.calculate_cgpa())
        print("====================================")

