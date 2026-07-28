from database import conn, cursor

# Add Student
def add_student():
    try:
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        gender = input("Enter Gender: ")
        course = input("Enter Course: ")
        email = input("Enter Email: ")
        phone = input("Enter Phone: ")

        sql = """
        INSERT INTO students(name, age, gender, course, email, phone)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        values = (name, age, gender, course, email, phone)

        cursor.execute(sql, values)
        conn.commit()
        print("\n✓ Student Added Successfully!")

    except ValueError:
        print("\n❌ Invalid input! Age must be a number.")
    except Exception as e:
        print(f"\n❌ Database Error: {e}")


# View Students
# Replace view_students in student.py with this:
def view_students():
    print("\n---------------------------------")
    print("1. Function started...") # This MUST show on screen
    
    try:
        print("2. Connecting to database query...")
        cursor.execute("SELECT * FROM students")
        
        print("3. Fetching student data...")
        students = cursor.fetchall()
        
        print("4. Raw data received from database:", students)
        
        if not students:
            print("\nResult: Table exists, but it is currently EMPTY.")
        else:
            print("\n--- Student Records ---")
            for student in students:
                print(student)
                
    except Exception as e:
        print(f"\n❌ CRITICAL DATABASE ERROR: {e}")
         
    print("---------------------------------")

# Search Student
def search_student():
    try:
        student_id = int(input("Enter Student ID: "))

        cursor.execute("SELECT * FROM students WHERE id=%s", (student_id,))
        student = cursor.fetchone()

        if student:
            print("\nStudent Found:")
            print(f"ID: {student[0]} | Name: {student[1]} | Course: {student[4]}")
        else:
            print("\nStudent not found.")
            
    except ValueError:
        print("\n❌ ID must be a number.")


# Update Student
def update_student():
    try:
        student_id = int(input("Enter Student ID: "))
        new_name = input("Enter New Name: ")

        cursor.execute(
            "UPDATE students SET name=%s WHERE id=%s",
            (new_name, student_id)
        )
        conn.commit()

        if cursor.rowcount > 0:
            print("\n✓ Student Updated Successfully!")
        else:
            print("\n❌ Student ID not found.")
            
    except ValueError:
        print("\n❌ ID must be a number.")


# Delete Student
def delete_student():
    try:
        student_id = int(input("Enter Student ID: "))

        cursor.execute(
            "DELETE FROM students WHERE id=%s",
            (student_id,)
        )
        conn.commit()

        if cursor.rowcount > 0:
            print("\n✓ Student Deleted Successfully!")
        else:
            print("\n❌ Student ID not found.")
            
    except ValueError:
        print("\n❌ ID must be a number.")