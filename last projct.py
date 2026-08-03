import json
from typing import Dict, List, Optional

# Parent Class
class Person:
    def __init__(self, name: str, person_id: str):
        self.__name = name.strip()
        self.__person_id = person_id.strip()

    @property
    def name(self):
        return self.__name

    @property
    def person_id(self):
        return self.__person_id

    def display_info(self):
        return f"Name: {self.name} | ID: {self.person_id}"

# Child Class (Inheritance)
class Student(Person):

    def __init__(self, name: str, student_id: str):
        super().__init__(name, student_id)
        self.__grades = {}
        self.__courses = []

    def enroll_course(self, course_code):
        if course_code not in self.__courses:
            self.__courses.append(course_code)

    def add_grade(self, course_code, grade):
        self.__grades[course_code] = grade
        self.enroll_course(course_code)

    def get_average(self):

        if len(self.__grades) == 0:
            return 0

        return sum(self.__grades.values()) / len(self.__grades)

    def get_letter_grade(self):

        average = self.get_average()

        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    # Method overriding
    def display_info(self):

        return (
            f"Student: {self.name} | "
            f"ID: {self.person_id} | "
            f"Average: {self.get_average():.2f} | "
            f"Grade: {self.get_letter_grade()}"
        )

    def to_dict(self):

        return {
            "name": self.name,
            "id": self.person_id,
            "grades": self.__grades,
            "courses": self.__courses
        }

    @classmethod
    def from_dict(cls, data):

        student = cls(data["name"], data["id"])

        student.__grades = data.get("grades", {})
        student.__courses = data.get("courses", [])

        return student

class Course:

    def __init__(self, code, name, instructor):

        self.__code = code.upper()
        self.__name = name
        self.__instructor = instructor
        self.__students = []

    @property
    def code(self):
        return self.__code

    def add_student(self, student_id):

        if student_id not in self.__students:
            self.__students.append(student_id)

    def display_info(self):

        return (
            f"{self.__code} - {self.__name} | "
            f"Instructor: {self.__instructor} | "
            f"Students: {len(self.__students)}"
        )

    def get_students(self):

        return self.__students

    def to_dict(self):

        return {
            "code": self.__code,
            "name": self.__name,
            "instructor": self.__instructor,
            "students": self.__students
        }

    @classmethod
    def from_dict(cls,data):

        course = cls(
            data["code"],
            data["name"],
            data["instructor"]
        )

        course.__students = data.get("students", [])

        return course

class Gradebook:

    def __init__(self):

        self.students = {}
        self.courses = {}

    def add_student(self,name,student_id):

        if student_id in self.students:
            return False

        self.students[student_id] = Student(name,student_id)

        return True

    def add_course(self,code,name,instructor):

        code = code.upper()

        if code in self.courses:
            return False

        self.courses[code] = Course(
            code,
            name,
            instructor
        )

        return True

    def enroll(self,student_id,course_code):

        course_code = course_code.upper()

        if student_id not in self.students:
            return False

        if course_code not in self.courses:
            return False

        self.students[student_id].enroll_course(course_code)

        self.courses[course_code].add_student(student_id)

        return True

    def add_grade(self,student_id,course_code,grade):

        course_code = course_code.upper()

        if student_id not in self.students:
            return False

        if course_code not in self.courses:
            return False

        self.students[student_id].add_grade(
            course_code,
            grade
        )

        self.courses[course_code].add_student(student_id)

        return True

    def save(self):

        data={

            "students":
            {
                sid:s.to_dict()
                for sid,s in self.students.items()
            },

            "courses":
            {
                code:c.to_dict()
                for code,c in self.courses.items()
            }

        }

        with open(
            "gradebook.json",
            "w"
        ) as file:

            json.dump(
                data,
                file,
                indent=4
            )

    def load(self):

        try:

            with open(
                "gradebook.json",
                "r"
            ) as file:

                data=json.load(file)

            self.students={
                sid:Student.from_dict(value)
                for sid,value in data["students"].items()
            }

            self.courses={
                code:Course.from_dict(value)
                for code,value in data["courses"].items()
            }

            return True

        except:

            return False

def main():

    gradebook=Gradebook()

    gradebook.load()

    while True:

        print("\n===== Student Gradebook & Course Manager =====")

        print("1. Add Student")
        print("2. Add Course")
        print("3. Enroll Student")
        print("4. Add Grade")
        print("5. View Students")
        print("6. View Courses")
        print("7. Save")
        print("0. Exit")

        choice=input("Choose: ")

        if choice=="1":

            name=input("Student name: ")
            sid=input("Student ID: ")

            if gradebook.add_student(name,sid):

                print("Student added")

            else:

                print("ID already exists")

        elif choice=="2":

            code=input("Course code: ")
            name=input("Course name: ")
            teacher=input("Instructor: ")

            if gradebook.add_course(code,name,teacher):

                print("Course added")

            else:

                print("Course exists")

        elif choice=="3":

            sid=input("Student ID: ")
            code=input("Course code: ")

            if gradebook.enroll(sid,code):

                print("Enrollment successful")

            else:

                print("Invalid data")

        elif choice=="4":

            sid=input("Student ID: ")
            code=input("Course code: ")

            grade=float(
                input("Grade: ")
            )

            if gradebook.add_grade(
                sid,
                code,
                grade
            ):

                print("Grade saved")

            else:

                print("Invalid data")

        elif choice=="5":

            for student in gradebook.students.values():

                print(student.display_info())

        elif choice=="6":

            for course in gradebook.courses.values():

                print(course.display_info())

        elif choice=="7":

            gradebook.save()

            print("Data saved")

        elif choice=="0":

            gradebook.save()

            print("Goodbye!")

            break

        else:

            print("Invalid choice")

if __name__=="__main__":

    main()