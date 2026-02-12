import json
from models.student import Student
from models.scholarship_student import ScholarshipStudent
from models.course import Course

class FileManager:

    @staticmethod
    def save_students(students):
        data = {}

        for student in students:
            data[student.roll_no] = {
                'name' : student.name,
                'age' : student.age,
                'role' : student.get_role(),
                'courses' : [
                    {
                        'course_id' : c.get_course_id(),
                        'course_name' : c.get_course_name()
                    }
                    for c in student.courses
                ],
                'grades' : student.get_grades(),
                'scholarship' : getattr(student, 'scholarship_amount', None)
            }

            with open('data/students.json', 'w') as file:
                json.dump(data, file, indent=4)

    @staticmethod
    def load_students():
        students = []

        try:
            with open('data/students.json', 'r') as file:
                data = json.load(file)
            
            for roll_no, info in data.items():
                if info['role'] == 'Scholarship Student':
                    student = ScholarshipStudent(
                        info['name'],
                        info['age'],
                        roll_no,
                        info['scholarship']
                    )
                else:
                    student = Student(info['name'], info['age'], roll_no)
                for c in info['courses']:
                    course = Course(c['course_id'], c['course_name'])
                    student.add_course(course)

                for course_id, grade in info['grades'].items():
                    student.add_grade(course_id, grade)

                students.append(student)

        except FileNotFoundError:
            pass

        return students