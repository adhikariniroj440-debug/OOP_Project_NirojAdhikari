from person import Person
from student import Student
class GradingSystem(Student):

    def __init__(self, name, student_id):
        super().__init__(name, student_id)

   
    def menu(self):

        while True:

            print("\n========== MENU ==========")
            print("1. Add Subject")
            print("2. Generate Report")
            print("3. Exit")

            try:

                choice = int(input("Enter Choice : "))

                if choice == 1:

                    subject = input("Enter Subject Name : ")

                    try:

                        marks = float(input("Enter Marks : "))

                        self.add_subject(subject, marks)

                        print("Subject Added Successfully.")

                    except ValueError as e:
                        print("Error :", e)

                
                elif choice == 2:

                    self.generate_report()

              
                elif choice == 3:

                    print("Thank You")
                    break

                else:

                    print("Invalid Choice.")

            except ValueError:

                print("Please enter numbers only.")