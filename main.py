from student import register_student, view_students
from file_handler import save_students, load_students


def main():

    students = load_students()

    while True:

        print("\n========== SAMSS MENU ==========")
        print("1. Register Student")
        print("2. View Student Records")
        print("3. Save Records")
        print("4. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            save_students(students)

        elif choice == "4":
            save_students(students)
            print("Records saved.")
            print("Exiting system...")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()