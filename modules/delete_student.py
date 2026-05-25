from db_config import conn, cursor

def delete_student():
    student_id = int(input("Enter Student ID: "))

    query = "DELETE FROM students WHERE id=%s"

    cursor.execute(query, (student_id,))
    conn.commit()

    print("Student Deleted Successfully")