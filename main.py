
import re
from database import get_connection


# -------------------------------
# INPUT VALIDATION
# -------------------------------

def get_valid_age():
    while True:
        try:
            age = int(input("Enter student age: "))

            if 1 <= age <= 100:
                return age

            print("Invalid age! Enter an age between 1 and 100.")

        except ValueError:
            print("Please enter numbers only.")


def get_valid_email():
    while True:
        email = input("Enter student email: ").strip()

        pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

        if re.fullmatch(pattern, email):
            return email

        print("Invalid email! Example: student@gmail.com")


def get_valid_student_id():
    while True:
        try:
            student_id = int(input("Enter Student ID: "))

            if student_id > 0:
                return student_id

            print("Student ID must be greater than zero.")

        except ValueError:
            print("Please enter a valid numeric Student ID.")


# -------------------------------
# ADD STUDENT
# -------------------------------

def add_student():
    print("\n--- ADD NEW STUDENT ---")

    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    age = get_valid_age()

    course = input("Enter course: ").strip()

    if not course:
        print("Course cannot be empty.")
        return

    email = get_valid_email()

    connection = None
    cursor = None

    try:
        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
        INSERT INTO students (name, age, course, email)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(query, (name, age, course, email))
        connection.commit()

        print("\nStudent added successfully!")
        print("Student ID:", cursor.lastrowid)

    except Exception as error:
        if connection:
            connection.rollback()
        print("Error adding student:", error)

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


# -------------------------------
# VIEW STUDENTS
# -------------------------------

def view_students():
    print("\n--- ALL STUDENTS ---")

    connection = None
    cursor = None

    try:
        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()

        if not students:
            print("No students found.")
            return

        for student in students:
            print("\n-------------------------")
            print("Student ID:", student[0])
            print("Name:", student[1])
            print("Age:", student[2])
            print("Course:", student[3])
            print("Email:", student[4])

        print("\nTotal Students:", len(students))

    except Exception as error:
        print("Error viewing students:", error)

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


# -------------------------------
# SEARCH STUDENT
# -------------------------------

def search_student():
    print("\n--- SEARCH STUDENT ---")

    student_id = get_valid_student_id()

    connection = None
    cursor = None

    try:
        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = "SELECT * FROM students WHERE student_id = %s"

        cursor.execute(query, (student_id,))
        student = cursor.fetchone()

        if student:
            print("\nStudent Found!")
            print("Student ID:", student[0])
            print("Name:", student[1])
            print("Age:", student[2])
            print("Course:", student[3])
            print("Email:", student[4])
        else:
            print("Student not found.")

    except Exception as error:
        print("Error searching student:", error)

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


# -------------------------------
# UPDATE STUDENT
# -------------------------------

def update_student():
    print("\n--- UPDATE STUDENT ---")

    student_id = get_valid_student_id()

    connection = None
    cursor = None

    try:
        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM students WHERE student_id = %s",
            (student_id,)
        )

        student = cursor.fetchone()

        if not student:
            print("Student not found.")
            return

        print("\nCurrent Details:", student)

        name = input("Enter new name: ").strip()

        if not name:
            print("Name cannot be empty.")
            return

        age = get_valid_age()

        course = input("Enter new course: ").strip()

        if not course:
            print("Course cannot be empty.")
            return

        email = get_valid_email()

        query = """
        UPDATE students
        SET name = %s, age = %s, course = %s, email = %s
        WHERE student_id = %s
        """

        values = (name, age, course, email, student_id)

        cursor.execute(query, values)
        connection.commit()

        print("\nStudent updated successfully!")

    except Exception as error:
        if connection:
            connection.rollback()
        print("Error updating student:", error)

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


# -------------------------------
# DELETE STUDENT
# -------------------------------

def delete_student():
    print("\n--- DELETE STUDENT ---")

    student_id = get_valid_student_id()

    connection = None
    cursor = None

    try:
        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM students WHERE student_id = %s",
            (student_id,)
        )

        student = cursor.fetchone()

        if not student:
            print("Student not found.")
            return

        print("\nStudent Details:", student)

        confirm = input(
            "Are you sure you want to delete? (yes/no): "
        ).strip().lower()

        if confirm == "yes":
            cursor.execute(
                "DELETE FROM students WHERE student_id = %s",
                (student_id,)
            )

            connection.commit()
            print("Student deleted successfully!")

        else:
            print("Deletion cancelled.")

    except Exception as error:
        if connection:
            connection.rollback()
        print("Error deleting student:", error)

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


# -------------------------------
# MAIN MENU
# -------------------------------

def main_menu():

    while True:

        print("\n====================================")
        print("       STUDENT MANAGEMENT SYSTEM")
        print("====================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("====================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("\nThank you for using Student Management System!")
            print("Application closed.")
            break

        else:
            print("Invalid choice! Please select between 1 and 6.")


# -------------------------------
# START APPLICATION
# -------------------------------

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nApplication stopped by user.")
