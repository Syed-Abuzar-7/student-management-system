from models.person import Person
from models.course import Course

class Student(Person):
    def __init__(self, name, age, roll_no):
        super().__init__(name, age)
        self.roll_no = roll_no
        self.courses = []
        self.__grades = {}

    def get_role(self):
        return "Student"
    
    def add_course(self, course: Course):
        self.courses.append(course)

    def add_grade(self, course_name, grade):
        self.__grades[course_name] = grade

    def get_grades(self):
        return self.__grades
    
