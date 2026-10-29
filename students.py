class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grade = []
    def get_grades(self):
        return list(self.__grade)
    def add_grades(self, grade):
        if not isinstance(grade, (int, float)) or isinstance(grade, bool):
            raise TypeError("Grade must be numerical.")
        if not 0<= grade <=100:
            raise ValueError("Grade must be between 0 and 100.")
        self.__grade.append(grade)
    def calculate_average(self):
        if len(self.__grade) == 0:
            return 0
        return sum(self.__grade) / len(self.__grade)
    def calculate_grade(self):
        if not self.__grade:
            return "N/A"
        avg = self.calculate_average()
        if avg>=90:
            return "A"
        elif avg >=80:
            return "B"
        elif avg >=70:
            return "c"
        elif avg >=60:
            return "D"
        else:
            return "F"
    def display_info(self):
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Grades:", self.get_grades())
        print("Average grade:", round(self.calculate_average(), 2))
        print("Final grade:", self.calculate_grade())
        

class GraduateStudent(Student):
    def __init__(self, name, student_id, program_title):
        super().__init__(name, student_id)
        self.program_title=program_title

    def display_info(self):
        print("GRADUATE STUDENT")
        super().display_info()
        print("Program Title:", self.program_title)

class UndergraduateStudent(Student):
    def __init__(self, name, student_id, major):
        super().__init__(name, student_id)
        self.major=major
    def display_info(self):
        print("UNDERGRADUATE STUDENT")
        super().display_info()
        print("Major:", self.major)