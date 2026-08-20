import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

while True:

    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Insert")
    print("2. Display")
    print("3. Search")
    print("4. Update")
    print("5. Delete")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:

        id = int(input("ID: "))
        name = input("Name: ")
        age = int(input("Age: "))
        course = input("Course: ")
        marks = float(input("Marks: "))

        cursor.execute(
            "INSERT INTO students VALUES(%s,%s,%s,%s,%s)",
            (id, name, age, course, marks)
        )

        con.commit()
        print("Student inserted")

    elif choice == 2:

        cursor.execute("SELECT * FROM students")

        for student in cursor.fetchall():
            print(student)

    elif choice == 3:

        id = int(input("Enter ID: "))

        cursor.execute(
            "SELECT * FROM students WHERE id=%s",
            (id,)
        )

        student = cursor.fetchone()

        if student:
            print(student)
        else:
            print("Student not found")

    elif choice == 4:

        id = int(input("Enter ID: "))
        marks = float(input("Enter new marks: "))

        cursor.execute(
            "UPDATE students SET marks=%s WHERE id=%s",
            (marks, id)
        )

        con.commit()
        print("Student updated")

    elif choice == 5:

        id = int(input("Enter ID: "))

        cursor.execute(
            "DELETE FROM students WHERE id=%s",
            (id,)
        )

        con.commit()
        print("Student deleted")

    elif choice == 6:

        break

    else:
        print("Invalid choice")

cursor.close()
con.close()