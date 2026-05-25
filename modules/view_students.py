from db_config import cursor

def view_students():
    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()

    print("\n===== STUDENT RECORDS =====")

    for row in records:
        print("----------------------------")
        print("ID:", row[0])
        print("Name:", row[1])
        print("Age:", row[2])
        print("Year:", row[3])
        print("Marks:", row[4])
        print("Department:", row[5])