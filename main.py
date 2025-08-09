# main.py
from models import Student, Course
from functions import save_data, load_data, find_student, find_course

def main():
    students, courses = load_data()

    while True:
        print("\n==== Student Management System ====")
        print("1. Add New Student")
        print("2. Add New Course")
        print("3. Enroll Student in Course")
        print("4. Add Grade for Student")
        print("5. Display Student Details")
        print("6. Display Course Details")
        print("7. Save Data to File")
        print("8. Load Data from File")
        print("0. Exit")

        choice = input("Select Option: ").strip()

        if choice == "1":
            name = input("Enter Name: ").strip()
            age = input("Enter Age: ").strip()
            address = input("Enter Address: ").strip()
            student_id = input("Enter Student ID: ").strip()

            if student_id in students:
                print(f"Student ID {student_id} already exists.")
                continue
            try:
                age = int(age)
            except ValueError:
                print("Invalid age input.")
                continue

            student = Student(name, age, address, student_id)
            students[student_id] = student
            print(f"Student {name} (ID: {student_id}) added successfully.")

        elif choice == "2":
            course_name = input("Enter Course Name: ").strip()
            course_code = input("Enter Course Code: ").strip()
            instructor = input("Enter Instructor: ").strip()

            if course_code in courses:
                print(f"Course Code {course_code} already exists.")
                continue

            course = Course(course_name, course_code, instructor)
            courses[course_code] = course
            print(f"Course {course_name} (Code: {course_code}) created with instructor {instructor}.")

        elif choice == "3":
            student_id = input("Enter Student ID: ").strip()
            course_code = input("Enter Course Code: ").strip()

            student = find_student(student_id, students)
            course = find_course(course_code, courses)

            if not student:
                print(f"Student ID {student_id} not found.")
                continue
            if not course:
                print(f"Course Code {course_code} not found.")
                continue

            student.enroll_course(course_code)
            course.add_student(student_id)
            print(f"Student {student.name} (ID: {student_id}) enrolled in {course.course_name} (Code: {course_code}).")

        elif choice == "4":
            student_id = input("Enter Student ID: ").strip()
            course_code = input("Enter Course Code: ").strip()
            grade = input("Enter Grade: ").strip().upper()

            student = find_student(student_id, students)
            course = find_course(course_code, courses)

            if not student:
                print(f"Student ID {student_id} not found.")
                continue
            if not course:
                print(f"Course Code {course_code} not found.")
                continue
            if course_code not in student.courses:
                print(f"Student {student.name} is not enrolled in {course.course_name}. Cannot assign grade.")
                continue

            student.add_grade(course_code, grade)
            print(f"Grade {grade} added for {student.name} in {course.course_name}.")

        elif choice == "5":
            student_id = input("Enter Student ID: ").strip()
            student = find_student(student_id, students)
            if not student:
                print(f"Student ID {student_id} not found.")
            else:
                print("\nStudent Information:")
                student.display_student_info()

        elif choice == "6":
            course_code = input("Enter Course Code: ").strip()
            course = find_course(course_code, courses)
            if not course:
                print(f"Course Code {course_code} not found.")
            else:
                print("\nCourse Information:")
                course.display_course_info()

        elif choice == "7":
            save_data(students, courses)

        elif choice == "8":
            students, courses = load_data()

        elif choice == "0":
            print("Exiting Student Management System. Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
