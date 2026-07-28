from student import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)

def main():
    while True:
        print("\n===================================")
        print("   STUDENT MANAGEMENT SYSTEM")
        print("===================================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("===================================")

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            add_student()
            input("\nPress Enter to return to menu...")  # Pauses screen

        elif choice == "2":
            print("Choice 2 selected. Running view_students()...")
            view_students()
            input("\nPress Enter key to return to menu...") 

        elif choice == "3":
            search_student()
            input("\nPress Enter to return to menu...")

        elif choice == "4":
            update_student()
            input("\nPress Enter to return to menu...")

        elif choice == "5":
            delete_student()
            input("\nPress Enter to return to menu...")

        elif choice == "6":
            print("\nExiting System. Goodbye!")
            break

        else:
            print("\n❌ Invalid choice! Please select 1 to 6.")

if __name__ == "__main__":
    main()