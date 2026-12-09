# **Student Grade Management System**

## Project description

A **Python-based** application developed to enable teachers to manage student records, enter and process grades, calculate academic results, store and retrieve data, and apply software development practices such as object-oriented programming, testing, version control, documentation, and deployment.

## Objectives

- Create and manage student records.
- Store grades privately and validate grades before adding them.
- Calculate each student's average and final letter grade.
- Display each student's information including undergraduate and graduate records.
- Sort students in ascending order by average grade.
- Save student records to a file and read them back.
- Test the main features.

## Features

- **Student class:** Stores a student's name, ID, and private list of grades.
- **Grade validation:** Accepts numerical grades between 0 and 100 only and rejects Boolean and non-numerical values.
- **Grade calculations:** Calculates the average and assigns a letter grade.

| Average grade | Final grade |
|---|---|
| 90–100 | A |
| 80–89.99 | B |
| 70–79.99 | C |
| 60–69.99 | D |
| Below 60 | F |

- **Inheritance:** `UndergraduateStudent` and `GraduateStudent` inherit from `Student`.
- **Information display:** Displays the student's details, grades, average, and final grade, with their major or program title.
- **Sorting:** Uses bubble sort to arrange students by average grade in ascending order.
- **File handling:** Saves student records to `students.txt` and reads records from the file.
- **Unit testing:** Uses Python's `unittest` library to test validation, calculations, file handling, and missing-file behaviour.

## Requirements

- Python 3
- Git
- Python standard libraries:
  - `os`
  - `unittest`

## Repository structure

```
Coursework/
├── milestone1.py   # Milestone 1: first version of the Student class
├── students.py     # final program: classes, functions, unit tests and demos
└── README.md       # this documentation
```

## Installation

1. Install Python 3 then check if it works: 
   ```bash
   python --version
   ``` 
   On Linux and Raspberry Pi, use `python3 --version`.
2. Clone the github repository.
   Example:

   ``` bash
   git clone https://github.com/rrrahaf/Coursework.git
   ```
3. Go to the project directory.
   Example:
   ```bash
   cd Coursework
   ```
*Replace the example URL and folder name with your own.*

## Usage

Run the file from the project folder:

```bash
python students.py
```

When you run it, the program:

1. Runs the unit tests and prints a report.
2. Creates students, adds grades to them and displays their information.
3. Sorts a group of students by average grade, lowest to highest, and displays them.
4. Saves student records to `test_students.txt`, reads them back and displays them.
5. Tries to read a file that does not exist and prints `File not found.`

Example:

```python
s = UndergraduateStudent("Ahmed", 101, "Computer Science")
s.add_grades(85)
s.add_grades(90)
print(s.calculate_average())   # 87.5
print(s.calculate_grade())     # B
s.display_info()
```

## Code breakdown

| Part | Description |
|---|---|
| `Student` | Base class with `name`, `student_id` and a private list `__grades`. |
| `get_grades()` | Returns a copy of the student's list of grades |
| `add_grades(grade)` | Raises `TypeError` for non-numerical inputs and booleans, and `ValueError` outside 0 to 100. |
| `calculate_average()` | Sum divided by count, returns 0 when there are no grades. |
| `calculate_grade()` | Returns A, B, C, D or F from the average, or `"N/A"` with no grades. |
| `display_info()` | Prints name, ID, grades, average and final grade. |
| `UndergraduateStudent` | Inherits from `Student`, adds `major`, overrides `display_info()`. |
| `GraduateStudent` | Inherits from `Student`, adds `program_title`, overrides `display_info()`. |
| `grades_sort(students)` | Bubble sort by average in ascending order. |
| `save_students(students, filename)` | Writes every student in the list to a text file, one line per student. Uses `with` so the file is closed automatically. |
| `read_students(filename)` |  Reads the file and returns a list of student objects. A missing file prints `File not found.` and returns `[]`. |
| `TestStudentSystem` | The `unittest` class with 8 tests. |

File format, one student per line:

```
GraduateStudent,Mona,102,Data Science,60;70;65
```

The values are type, name, ID, major or program title, and grades separated by semicolons.

## Testing

The project uses Python's `unittest` library. The tests are in the `TestStudentSystem` class inside `students.py` and run automatically when the file is executed:

```bash
python students.py
```

The test cases cover:

- Correct average and final-grade calculations. `test_valid_average`
- Averages that are not whole numbers. `test_average_not_whole_number`
- Rejection of invalid grades, including values below 0, above 100, strings, and Boolean values. `test_invalid_grades_rejected`
- Acceptance of boundary grades 0 and 100. `test_boundary_grades_accepted`
- Students with no grades. `test_no_grades`
- Reading student records from a file. `test_read_file_correctly`, `test_save_then_read_round_trip`
- Handling a missing file without crashing. `test_missing_file`

Expected result in the terminal:
```
Ran 8 tests in 0.00xs

OK
```
The missing-file test prints `File not found.` during the run. This is expected.


## Deployment instructions

These steps run the system on a target device such as a Raspberry Pi or a Linux simulator.

1. Open a terminal.
2. Check that Python 3 and Git are installed:
   ```bash
   python3 --version
   git --version
   ```
3. Clone the repository and open the folder:
   ```bash
   git clone https://github.com/rrrahaf/Coursework.git
   cd Coursework
   ```
4. Run the program:
   ```bash
   python3 students.py
   ```
5. Check the result. You should see:
   -  `Ran 8 tests`, then `OK`
   - the students displayed, with the sorted group in ascending order
   - `File not found.` followed by `[]`


Files are saved in the folder you run the program from, so run it from the project folder.


### Declaration of AI use
I declare that Generative AI was used to support brainstorming, language improvement, document structure. The use of AI-generated content did not exceed 40% of the submitted work. I have independently reviewed and verified all technical content, sources, references, calculations, engineering decisions, and submitted work.