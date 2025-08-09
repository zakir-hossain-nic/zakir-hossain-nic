# functions.py
import json
from models import Student, Course

def save_data(students, courses, filename="student_data.json"):
    try:
        data = {
            "students": [
                {
                    "name": s.name,
                    "age": s.age,
                    "address": s.address,
                    "student_id": s.student_id,
                    "grades": s.grades,
                    "courses": s.courses,
                }
                for s in students.values()
            ],
            "courses": [
                {
                    "course_name": c.course_name,
                    "course_code": c.course_code,
                    "instructor": c.instructor,
                    "students": c.students,
                }
                for c in courses.values()
            ],
        }
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)
        print("All student and course data saved successfully.")
    except Exception as e:
        print(f"Error saving data: {e}")

def load_data(filename="student_data.json"):
    students = {}
    courses = {}
    try:
        with open(filename, "r") as f:
            data = json.load(f)
        for s in data.get("students", []):
            student = Student(s["name"], s["age"], s["address"], s["student_id"])
            student.grades = s.get("grades", {})
            student.courses = s.get("courses", [])
            students[student.student_id] = student

        for c in data.get("courses", []):
            course = Course(c["course_name"], c["course_code"], c["instructor"])
            course.students = c.get("students", [])
            courses[course.course_code] = course

        print("Data loaded successfully.")
    except FileNotFoundError:
        print("No saved data found, starting fresh.")
    except Exception as e:
        print(f"Error loading data: {e}")
    return students, courses

def find_student(student_id, students):
    return students.get(student_id, None)

def find_course(course_code, courses):
    return courses.get(course_code, None)
