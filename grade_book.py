import json
import os


class Course:
    def __init__(self, course_name):
        self.course_name = course_name
        self.marks = []

    def add_mark(self, mark):
        if not isinstance(mark, (int, float)) or isinstance(mark, bool):
            raise ValueError("Enter a valid number.")

        if mark < 0 or mark > 100:
            raise ValueError("Mark must be between 0 and 100.")

        self.marks.append(mark)

    def calculate_average(self):
        if len(self.marks) == 0:
            return 0

        return sum(self.marks) / len(self.marks)

    def calculate_grade(self):
        average = self.calculate_average()

        if len(self.marks) == 0:
            return "N/A"
        elif average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"


class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.courses = {}

    def add_course(self, course_name):
        if course_name not in self.courses:
            self.courses[course_name] = Course(course_name)

    def add_mark(self, course_name, mark):
        if course_name not in self.courses:
            raise ValueError("Course not found.")

        self.courses[course_name].add_mark(mark)

    def calculate_average(self):
        all_marks = []

        for course in self.courses.values():
            all_marks.extend(course.marks)

        if len(all_marks) == 0:
            return 0

        return sum(all_marks) / len(all_marks)


def save_data(students, filename="students.json"):
    data = []

    for student in students:
        student_data = {
            "student_id": student.student_id,
            "name": student.name,
            "courses": {}
        }

        for course_name, course in student.courses.items():
            student_data["courses"][course_name] = course.marks

        data.append(student_data)

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

    print("Data saved successfully!")


def load_data(filename="students.json"):
    students = []

    if not os.path.exists(filename):
        return students

    with open(filename, "r") as file:
        data = json.load(file)

    for student_data in data:
        student = Student(
            student_data["student_id"],
            student_data["name"]
        )

        for course_name, marks in student_data["courses"].items():
            student.add_course(course_name)

            for mark in marks:
                student.add_mark(course_name, mark)

        students.append(student)

    return students


def display_students(students):
    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nStudent ID:", student.student_id)
        print("Name:", student.name)

        for course in student.courses.values():
            print("Course:", course.course_name)
            print("Marks:", course.marks)
            print("Average:", course.calculate_average())
            print("Grade:", course.calculate_grade())

        print("Overall Average:", student.calculate_average())


def main():
    students = load_data()

    while True:
        print("\n===== STUDENT GRADE BOOK =====")
        print("1. Add Student")
        print("2. Add Course")
        print("3. Add Marks")
        print("4. View Students")
        print("5. Save Data")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            student_id = input("Enter student ID: ")
            name = input("Enter student name: ")

            student = Student(student_id, name)
            students.append(student)

            print("Student added successfully!")

        elif choice == "2":
            student_id = input("Enter student ID: ")

            student = next(
                (s for s in students if s.student_id == student_id),
                None
            )

            if student:
                course_name = input("Enter course name: ")
                student.add_course(course_name)
                print("Course added successfully!")
            else:
                print("Student not found.")

        elif choice == "3":
            student_id = input("Enter student ID: ")

            student = next(
                (s for s in students if s.student_id == student_id),
                None
            )

            if student:
                course_name = input("Enter course name: ")

                if course_name in student.courses:
                    try:
                        mark = float(input("Enter mark: "))
                        student.add_mark(course_name, mark)
                        print("Mark added successfully!")
                    except ValueError as error:
                        print("Error:", error)
                else:
                    print("Course not found.")
            else:
                print("Student not found.")

        elif choice == "4":
            display_students(students)

        elif choice == "5":
            save_data(students)

        elif choice == "6":
            save_data(students)
            print("Thank you!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()