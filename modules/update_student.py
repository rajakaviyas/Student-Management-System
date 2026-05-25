from db_config import conn, cursor

def update_student():
    student_id = int(input("Enter Student ID: "))
    new_marks = float(input("Enter New Marks: "))

    query = "UPDATE students SET marks=%s WHERE id=%s"

    cursor.execute(query, (new_marks, student_id))
    conn.commit()

    print("Marks Updated Successfully")