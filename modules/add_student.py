from db_config import conn, cursor

def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    year = input("Enter Year: ")
    marks = float(input("Enter Marks: "))
    dept = input("Enter Department: ")

    query = """
    INSERT INTO students(name, age, year, marks, department)
    VALUES(%s, %s, %s, %s, %s)
    """

    values = (name, age, year, marks, dept)

    cursor.execute(query, values)
    conn.commit()

    print("Student Added Successfully")