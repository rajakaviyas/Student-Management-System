from db_config import cursor

def search_student():
    student_id = int(input("Enter Student ID to Search: "))

    query = "SELECT * FROM students WHERE id=%s"

    cursor.execute(query, (student_id,))

    record = cursor.fetchone()

    if record:
        print("\n===== STUDENT FOUND =====")
        print("ID:", record[0])
        print("Name:", record[1])
        print("Age:", record[2])
        print("Year:", record[3])
        print("Marks:", record[4])
        print("Department:", record[5])
    else:
        print("Student Not Found")