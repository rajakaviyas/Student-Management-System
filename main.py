from modules.add_student import add_student
from modules.view_students import view_students
from modules.update_student import update_student
from modules.delete_student import delete_student
from modules.search_student import search_student

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == '1':
        add_student()

    elif choice == '2':
        view_students()

    elif choice == '3':
        update_student()

    elif choice == '4':
        delete_student()

    elif choice == '5':
        search_student()

    elif choice == '6':
        print("Exiting...")
        break

    else:
        print("Invalid Choice")