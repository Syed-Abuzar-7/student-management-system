from models.student import Student
from models.scholarship_student import ScholarshipStudent
from models.course import Course
from utils.file_manager import FileManager

def show_menu():
    print('\n===== Student Management System =====')
    print("1. Add Student")
    print("2. Add Scholarship Student")
    print("3. View All Students")
    print("4. Save & Exit")

def add_student(students):
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    roll_no = input("Enter roll number: ")

    student = Student(name, age, roll_no)
    students.append(student)

def add_scholarship_student(students):
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    roll_no = input("Enter roll number")
    
    scholarship = int(input("Enter scholarship amount: "))

    student = ScholarshipStudent(name, age, roll_no, scholarship)
    students.append(student)
    print("Scholarship student added successfully")

def view_students(students):
    if not students:
        print("No students found")
        return
    
    for s in students:
        print("\n-----------------")
        print("Name:", s.name)
        print("Age:", s.age)
        print("Roll No:", s.roll_no)
        print("Role:", s.get_role())

        print("Courses:")
        if s.courses:
            for c in s.courses:
                print(" ", c)
        else:
            print("  None")

        print("Grades:", s.get_grades())

def main():
    students = FileManager.load_students()

    while True:
        show_menu()
        choice = input("Choose an option (1-4): ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            add_scholarship_student(students)

        elif choice == "3":
            view_students(students)

        elif choice == "4":
            FileManager.save_students(students)
            print("Data saved." \
            "Exiting program...")
            break

        else:
            print("Invalid choice." \
            "Try again.")

if __name__ == "__main__":
    main()