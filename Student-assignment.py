import re


class Student:
    # Constructor to create a Student object
    def __init__(self, name, email, grades):
        self.name = name
        self.email = email
        self.grades = grades

    # Adds a new grade to the student's grades list
    def add_grade(self, grade):
        self.grades.append(grade)

    # Returns the average grade
    def average_grade(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    # Prints the student's information
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")

    # Returns the grades as a tuple
    def grades_tuple(self):
        return tuple(self.grades)

    #validate email format
    def is_valid_email(self):
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.com$"
        return re.match(pattern, self.email) is not None


# Function to safely get student by email using .get()
def get_student_by_email(email):
    return student_dict.get(email)


# Create 3 student objects
student1 = Student("Alice Johnson", "alice@gmail.com", [84, 92, 77])
student2 = Student("Bob Smith", "bob@yahoo.com", [93, 87, 94])
student3 = Student("Charlie Brown", "charlie@hotmail.com", [71, 82, 89])
9
# Add 2 new grades to each student
student1.add_grade(94)
student1.add_grade(84)

student2.add_grade(92)
student2.add_grade(84)

student3.add_grade(93)
student3.add_grade(77)

# Store students in a list for easier looping
students = [student1, student2, student3]

print("===== STUDENT INFORMATION =====")
for student in students:
    student.display_info()
    print(f"Average Grade: {student.average_grade():.2f}")
    print(f"Email Valid: {student.is_valid_email()}")
    print("-" * 30)

# Create dictionary mapping email -> Student object
student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3
}

print("\n===== GET STUDENT BY EMAIL =====")
search_email = "bob@yahoo.com"
found_student = get_student_by_email(search_email)

if found_student:
    print(f"Student found for {search_email}: {found_student.name}")
else:
    print("Student not found.")

# Create a set of all unique grades
unique_grades = set()
for student in students:
    unique_grades.update(student.grades)

print("\n===== UNIQUE GRADES =====")
print(unique_grades)

#  as a Tuple 
print("\n===== TUPLE CONVERTING =====")
grades_as_tuple = student1.grades_tuple()
print("Grades as tuple:", grades_as_tuple)

try:
    # Tuples are immutable, so this will raise an error
    grades_as_tuple[0] = 100
except TypeError as e:
    print("Cannot modify tuple because tuples are immutable.")
    print("Error:", e)

# List operations
print("\n===== LIST OPERATIONS =====")
for student in students:
    removed_grade = student.grades.pop()  # remove last grade
    print(f"{student.name} removed last grade: {removed_grade}")
    print(f"Updated grades: {student.grades}")
    print(f"First grade: {student.grades[0]}")
    print(f"Last grade: {student.grades[-1]}")
    print(f"Number of grades: {len(student.grades)}")
    print("-" * 30)

# Count how many grades are above 90 across all students
count_above_90 = 0
for student in students:
    for grade in student.grades:
        if grade > 90:
            count_above_90 += 1

print("\n===== BONUS =====")
print(f"Number of grades above 90 across all students: {count_above_90}")