import unittest
import tempfile
import os

from grade_book import Student, Course, save_data, load_data


class TestStudentGradeBook(unittest.TestCase):

    def test_add_mark(self):
        course = Course("MCA")
        course.add_mark(90)
        self.assertEqual(course.marks, [90])

    def test_average(self):
        course = Course("MCA")
        course.add_mark(90)
        course.add_mark(80)
        self.assertEqual(course.calculate_average(), 85)

    def test_grade_A(self):
        course = Course("MCA")
        course.add_mark(90)
        self.assertEqual(course.calculate_grade(), "A")

    def test_grade_F(self):
        course = Course("BCA")
        course.add_mark(50)
        self.assertEqual(course.calculate_grade(), "F")

    def test_invalid_mark(self):
        course = Course("MCA")

        with self.assertRaises(ValueError):
            course.add_mark(110)

    def test_add_course(self):
        student = Student("101", "Sri")
        student.add_course("MCA")
        self.assertIn("MCA", student.courses)

    def test_save_and_load(self):
        students = [
            Student("101", "Sri"),
            Student("102", "Mathi"),
            Student("103", "Suba")
        ]

        students[0].add_course("MCA")
        students[0].add_mark("MCA", 90)

        students[1].add_course("BCA")
        students[1].add_mark("BCA", 50)

        students[2].add_course("BCOM")
        students[2].add_mark("BCOM", 99)

        with tempfile.TemporaryDirectory() as folder:
            filename = os.path.join(folder, "students.json")

            save_data(students, filename)
            loaded = load_data(filename)

            self.assertEqual(len(loaded), 3)
            self.assertEqual(loaded[0].name, "Sri")
            self.assertEqual(loaded[1].name, "Mathi")
            self.assertEqual(loaded[2].name, "Suba")


if __name__ == "__main__":
    unittest.main()