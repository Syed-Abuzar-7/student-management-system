from models.student import Student

class ScholarshipStudent(Student):
    
    def __init__(self, name, age, roll_no, scholarship_amount):
        super().__init__(name, age, roll_no)
        self.scholarship_amount = scholarship_amount

    def get_role(self):
        return 'Scholarship Student'
    
    def get_scholarship(self):
        return self.scholarship_amount