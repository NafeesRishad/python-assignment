class Student:
    def __init__(self, name, student_id, email, age, department, marks=None):
        self.name = name
        self.student_id = student_id
        self.__email = email
        self.age = age
        self.department = department
        self.__marks = []

        if marks:
            self.add_marks(*marks)

    @property
    def email(self):
        return self.__email

    def add_marks(self, *marks):
        if not marks:
            raise ValueError("Provide at least one mark.")
        if len(self.__marks) + len(marks) > 6:
            raise ValueError("A student can have marks for at most 6 subjects.")
        if any(mark < 0 or mark > 100 for mark in marks):
            raise ValueError("Marks must be between 0 and 100.")
        self.__marks.extend(marks)

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        print(f"Email: {self.email}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")
        print(f"Marks: {', '.join(map(str, self.__marks))}")

    def calculate_result(self):
        if not self.__marks:
            raise ValueError("Add marks before calculating a result.")
        return sum(self.__marks) / len(self.__marks)

    def get_student_type(self):
        return "Student"


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester, marks=None):
        super().__init__(name, student_id, email, age, department, marks)
        self.semester = semester

    def display_info(self):
        super().display_info()
        print(f"Semester: {self.semester}")

    def calculate_result(self):
        average = super().calculate_result()
        status = "Pass" if average >= 40 else "Needs improvement"
        return f"Undergraduate average: {average:.2f} ({status})"

    def get_student_type(self):
        return "Undergraduate Student"


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic, marks=None):
        super().__init__(name, student_id, email, age, department, marks)
        self.research_topic = research_topic

    def display_info(self):
        super().display_info()
        print(f"Research Topic: {self.research_topic}")

    def calculate_result(self):
        average = super().calculate_result()
        status = "Pass" if average >= 50 else "Needs improvement"
        return f"Graduate average: {average:.2f} ({status})"

    def get_student_type(self):
        return "Graduate Student"


while True:
    student_count = input("Enter the number of students: ").strip()
    if student_count.isdigit() and int(student_count) > 0:
        student_count = int(student_count)
        break
    print("Enter a positive whole number.\n")

students = []

while len(students) < student_count:
    print(f"\nStudent {len(students) + 1}")
    name = input("Enter the name of the student: ")
    student_id = input("Enter the student ID: ")
    email = input("Enter the email: ")
    age = input("Enter the age: ")
    department = input("Enter the department: ")
    student_type = input("Student type - Undergraduate/Graduate (UG/G): ").strip().upper()

    if student_type not in ("UG", "G"):
        print("Enter UG or G.")
        continue

    while True:
        try:
            marks = [int(mark) for mark in input(
                "Enter marks for 1 to 6 subjects (0-100), separated by spaces: "
            ).split()]
            if not 1 <= len(marks) <= 6 or any(mark < 0 or mark > 100 for mark in marks):
                raise ValueError
            break
        except ValueError:
            print("Enter 1 to 6 whole-number marks, each between 0 and 100.")

    if student_type == "UG":
        semester = input("Enter the semester number: ")
        student = UndergraduateStudent(
            name, student_id, email, age, department, semester, marks
        )
    else:
        research_topic = input("Enter the research topic: ")
        student = GraduateStudent(
            name, student_id, email, age, department, research_topic, marks
        )

    students.append(student)

print("\nStudent records")
for student in students:
    print(f"\nStudent type: {student.get_student_type()}")
    student.display_info()
    print(student.calculate_result())
