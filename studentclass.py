class Student:
    # Initialzie with name, email, grades
    def __init__(self, name, email, grades):
        self.name = name
        self.email = email
        self.grades = grades

    # Method to add a grade
    def add_grade(self, grade):
        self.grades.append(grade)
        return
    
    # Method that returns average of grades
    def average_grade(self):
        return sum(self.grades) / len(self.grades)
    
    # Method that displays all student info
    def display_info(self):
        print(self.name)
        print(self.email)
        print(self.grades)

    #Method that returns a tuple of all a students grades
    def grades_tuple(self):
        grade_tuple = ()
        for grade in self.grades:
            grade_tuple.append(grade)

# Student1 initialize, add 2 grades, show info, show grade average
student1 = Student("bob", "bob@bob.bob", [91,20,30,40,22,94,93])
student1.add_grade(25)
student1.add_grade(23)
student1.display_info()
print(student1.average_grade())

# Student2 initialize, add a grade, show info, show grade average
student2 = Student("tom", "tom@tom.tom", [50,50,92,50])
student2.add_grade(91)
student2.add_grade(51)
student2.display_info()
print(student2.average_grade())

# Student3 initialize, add a grade, show info, show grade average
student3 = Student("phil", "phil@phil.com", [80,20,70,99,91])
student3.add_grade(44)
student3.add_grade(84)
student3.display_info()
print(student3.average_grade())

print()

# Initialize dictionary that maps student emails to students
student_dict = {student1.email: student1, student2.email: student2, student3.email: student3}

# Function that takes an email and returns the corresponding student from student_dict
def get_student_by_email(email):
    return student_dict[email]

# Create a set of all unique grades from all students
grade_set = set()
for email in student_dict:
    student = get_student_by_email(email)
    for grade in student.grades:
        grade_set.add(grade)
print("All unique grades: ")
print(grade_set)
print()

# Create a tuple of a students grade using the grades_tuple method
grade_tuple = student1.grades_tuple

# Try to change a value in the tuple and print an error message
try:
    grade_tuple[0] = "New Value"
except TypeError:
    print("You can't change a tuple value :(")

# Remove final grade, show first grade, show last grade, show number of grades
i=1
print()
for student in student_dict:
    grades = student_dict[student].grades
    print("Current student: student" + str(i))
    print("Removed: " + str(grades.pop()))
    print("First grade: " + str(grades[0]))
    print("Last grade: " + str(grades[len(grades)-1]))
    print("Number of grades: " + str(len(grades)))
    print()
    i += 1

# Show the number of grades above 90
count = 0
for student in student_dict:
    for grade in student_dict[student].grades:
        if grade >= 90:
            count += 1
print("Number of grades above 90: " + str(count))
