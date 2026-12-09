import os
import unittest

# MILESTONES 1 and 3
class Student:                                          #Base class with student's name, id and a private grades.
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = []                              # private attribute to store grades

    def get_grades(self):                                # returns a copy of the grades so outside code cannot change the original
        return list(self.__grades)
    
    def add_grades(self, grade):                        #validates the grade and adds it to the list of grades
        if not isinstance(grade, (int, float)) or isinstance(grade, bool):
            raise TypeError("Grade must be numerical.")
        if not 0 <= grade <= 100:
            raise ValueError("Grade must be between 0 and 100.")
        self.__grades.append(grade)

    def calculate_average(self):                    # calculates and returns the average of the grades and returns 0 if there are no grades
        if len(self.__grades) == 0:
            return 0
        return sum(self.__grades) / len(self.__grades)
    
    def calculate_grade(self):          # returns the letter grade based on the average of the grades, returns "N/A" if there are no grades
        if not self.__grades:
            return "N/A"
        avg = self.calculate_average()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >=70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"
        
    def display_info(self):                          # prints the student's info
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Grades:", self.get_grades())
        print("Average grade:", round(self.calculate_average(), 2))
        print("Final grade:", self.calculate_grade())

# MILESTONE 4
class GraduateStudent(Student):                      # graduate student class that inherits from Student and adds a program title attribute
    def __init__(self, name, student_id, program_title):
        super().__init__(name, student_id)                              # reuse the parent constructor
        self.program_title = program_title

    def display_info(self):
        print("GRADUATE STUDENT")
        super().display_info()                           # inherited details first
        print("Program Title:", self.program_title)


class UndergraduateStudent(Student):                             #an undergraduate student class, adds a major attribute
    def __init__(self, name, student_id, major):
        super().__init__(name, student_id)
        self.major = major
    def display_info(self):
        print("UNDERGRADUATE STUDENT")
        super().display_info()
        print("Major:", self.major)

# MILESTONE 6
def grades_sort(students):                      # bubble sort: lowest average to highest
    n = len(students)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if students[j].calculate_average() > students[j+1].calculate_average():
                students[j], students[j+1] = students[j+1], students[j]
                swapped = True
        if not swapped:                         # no swaps means the list is already sorted
            break
    return students

# MILESTONE 7
def save_students(students, filename="students.txt"):   # writes one line per student: type,name,id,program/major,grade;grade;grade;....
    with open(filename, "w", encoding="utf-8") as f:    # 'with' closes the file automatically, even if an error occurs
        for s in students:
            if isinstance(s, GraduateStudent):
                student_type = "GraduateStudent"
                program_major = s.program_title
            elif isinstance(s, UndergraduateStudent):
                student_type = "UndergraduateStudent"
                program_major = s.major
            else:
                student_type = "Student"
                program_major = "N/A"
            grades = ";".join(str(g) for g in s.get_grades())
            f.write(f"{student_type},{s.name},{s.student_id},{program_major},{grades}\n")


def read_students(filename="students.txt"):             # reads the file and returns a list of student objects, if file is missing or doesnt exist it prints a message and returns an empty list
    students = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                student_type, name, student_id, program_major, grades = line.strip().split(",")
                if student_type == "GraduateStudent":
                    s = GraduateStudent(name, student_id, program_major)
                elif student_type == "UndergraduateStudent":
                    s = UndergraduateStudent(name, student_id, program_major)
                else:
                    s = Student(name, student_id)

                if grades:                          # grades come back as text, so convert them to numbers
                    for g in grades.split(";"):
                        s.add_grades(float(g))

                students.append(s)
    except FileNotFoundError:
        print("File not found.")
    return students

# MILESTONE 8
class TestStudentSystem(unittest.TestCase):
    def setUp(self):
        if os.path.exists("students.txt"):
            os.remove("students.txt")

    def tearDown(self):
        if os.path.exists("students.txt"):
            os.remove("students.txt")

    # 1. Valid grades give the correct average
    def test_valid_average(self):
        s = UndergraduateStudent("Ahmed", 101, "CS")
        for g in (85, 90, 80):
            s.add_grades(g)
        self.assertEqual(s.get_grades(), [85, 90, 80])
        self.assertEqual(s.calculate_average(), 85)
        self.assertEqual(s.calculate_grade(), "B")

    def test_average_not_whole_number(self):
        s = GraduateStudent("Mona", 102, "AI")
        for g in (1, 2, 2):
            s.add_grades(g)
        self.assertAlmostEqual(s.calculate_average(), 1.6667, places=4)

        # 2. Invalid grades are rejected (add_grades raises an error)
    def test_invalid_grades_rejected(self):
        s = UndergraduateStudent("Sara", 103, "Eng")
        with self.assertRaises(ValueError):
            s.add_grades(-1)                 # below the lower boundary
        with self.assertRaises(ValueError):
            s.add_grades(101)               # above the upper boundary
        with self.assertRaises(TypeError):
            s.add_grades("90")               # wrong type; string instead of number
        with self.assertRaises(TypeError):
            s.add_grades(True)                  # wrong type; boolean instead of number
        self.assertEqual(s.get_grades(), [])             # grades were invalid, so nothing stored, list is empty
        s.add_grades(80)
        self.assertEqual(s.get_grades(), [80])

    def test_boundary_grades_accepted(self):
        s = UndergraduateStudent("Sara", 103, "Eng")
        s.add_grades(0)                              # boundary value
        s.add_grades(100)                            # boundary value
        self.assertEqual(s.get_grades(), [0, 100])

    # 3. A student with no grades is handled correctly
    def test_no_grades(self):
        s = GraduateStudent("Mona", 102, "AI")
        self.assertEqual(s.get_grades(), [])
        self.assertEqual(s.calculate_average(), 0)
        self.assertEqual(s.calculate_grade(), "N/A")

    # 4. A file containing student information is read correctly
    def test_read_file_correctly(self):
        with open("students.txt", "w") as f:
            f.write("GraduateStudent,Mona,102,Data Science,60;70;65\n")
            f.write("UndergraduateStudent,Ahmed,101,Computer Science,85;90;80\n")
        loaded = read_students("students.txt")
        self.assertEqual(len(loaded), 2)
        self.assertIsInstance(loaded[0], GraduateStudent)
        self.assertEqual(loaded[0].name, "Mona")
        self.assertEqual(loaded[0].program_title, "Data Science")
        self.assertEqual(loaded[0].get_grades(), [60.0, 70.0, 65.0])
        self.assertIsInstance(loaded[1], UndergraduateStudent)
        self.assertEqual(loaded[1].name, "Ahmed")
        self.assertEqual(loaded[1].major, "Computer Science")
        self.assertEqual(loaded[1].get_grades(), [85.0, 90.0, 80.0])
        self.assertEqual(loaded[1].calculate_average(), 85)

    def test_save_then_read_round_trip(self):
        s = UndergraduateStudent("Ahmed", 101, "CS")
        s.add_grades(70)
        s.add_grades(80)
        save_students([s], "students.txt")
        loaded = read_students("students.txt")
        self.assertEqual(len(loaded), 1)
        self.assertIsInstance(loaded[0], UndergraduateStudent)
        self.assertEqual(loaded[0].calculate_average(), 75)

    # 5. A missing file does not crash the program
    def test_missing_file(self):
        self.assertFalse(os.path.exists("students.txt"))
        self.assertEqual(read_students("students.txt"), [])

unittest.main(argv=["ignored"], exit=False)

# MILESTONE 5
student1 = UndergraduateStudent("Rahaf Mohammed", "CU2500935", "Electrical Engineering")
student2 = GraduateStudent("Omar Ali", "U1001", "Electrical Engineering")
student1.add_grades(90)
student1.add_grades(80)
student1.add_grades(70)
student2.add_grades(78)
student2.add_grades(85)
student2.add_grades(69)
student1.display_info()
print()
student2.display_info()

# MILESTONE 6 demo
s1=UndergraduateStudent("Rahaf","CU2500935", "Electrical Engineering")
s2=GraduateStudent("Salma","CU2600935", "Mechanical Engineering")
s3=UndergraduateStudent("Ahmed","CU2500905", "Computer Science")
s1.add_grades(90)
s1.add_grades(70)
s1.add_grades(80)

s2.add_grades(65)
s2.add_grades(65)
s2.add_grades(65)

s3.add_grades(20)
s3.add_grades(50)
s3.add_grades(70)

student=[s1, s2, s3]
grades_sort(student)
for i in student:
    i.display_info()
    print()


# MILESTONE 7 demo
s1 = UndergraduateStudent("Ahmed", 101, "Computer Science")
s2 = GraduateStudent("Mona", 102, "Data Science")
for g in (85, 90, 80):
    s1.add_grades(g)
for g in (60, 70, 65):
    s2.add_grades(g)

save_students([s1, s2], "test_students.txt")

loaded = read_students("test_students.txt")
for s in loaded:
    s.display_info()
    print("--------------------")

result = read_students("missing_file.txt")          # prints: File not found.
print(result)                                       # []

os.remove("test_students.txt")                       # remove the demo file