from employee import Employee
from room import Room
from task import Task
from manager import HousekeepingManager


def show_menu():
    """Display the main menu."""
    print("\n===== HOTEL HOUSEKEEPING MANAGEMENT SYSTEM =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Update Employee Phone")
    print("4. Delete Employee")
    print("5. Add Room")
    print("6. View Rooms")
    print("7. Update Room Status")
    print("8. Delete Room")
    print("9. Add Cleaning Task")
    print("10. View Tasks")
    print("11. Update Task Status")
    print("12. Delete Task")
    print("13. Save Data")
    print("14. Load Data")
    print("15. System Summary")
    print("0. Exit")


def add_employee_menu(manager):
    """Collect employee details from the user and add employee."""
    employee_id = input("Enter employee ID: ")
    name = input("Enter employee name: ")
    position = input("Enter position: ")
    phone = input("Enter phone number: ")

    employee = Employee(employee_id, name, position, phone)
    manager.add_employee(employee)
    print("Employee added successfully.")


def add_room_menu(manager):
    """Collect room details from the user and add room."""
    room_number = input("Enter room number: ")
    room_type = input("Enter room type: ")
    status = input("Enter room status: ")

    room = Room(room_number, room_type, status)
    manager.add_room(room)
    print("Room added successfully.")


def add_task_menu(manager):
    """Collect task details from the user and add task."""
    task_id = input("Enter task ID: ")
    employee_id = input("Enter employee ID: ")
    room_number = input("Enter room number: ")
    task_status = input("Enter task status: ")

    task = Task(task_id, employee_id, room_number, task_status)
    manager.add_task(task)


def main():
    """Run the main program loop."""
    manager = HousekeepingManager()
    manager.load_all()

    while True:
        show_menu()

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if choice == 1:
            add_employee_menu(manager)

        elif choice == 2:
            manager.view_employees()

        elif choice == 3:
            employee_id = input("Enter employee ID: ")
            new_phone = input("Enter new phone number: ")
            manager.update_employee_phone(employee_id, new_phone)

        elif choice == 4:
            employee_id = input("Enter employee ID to delete: ")
            manager.delete_employee(employee_id)

        elif choice == 5:
            add_room_menu(manager)

        elif choice == 6:
            manager.view_rooms()

        elif choice == 7:
            room_number = input("Enter room number: ")
            new_status = input("Enter new room status: ")
            manager.update_room_status(room_number, new_status)

        elif choice == 8:
            room_number = input("Enter room number to delete: ")
            manager.delete_room(room_number)

        elif choice == 9:
            add_task_menu(manager)

        elif choice == 10:
            manager.view_tasks()

        elif choice == 11:
            task_id = input("Enter task ID: ")
            new_status = input("Enter new task status: ")
            manager.update_task_status(task_id, new_status)

        elif choice == 12:
            task_id = input("Enter task ID to delete: ")
            manager.delete_task(task_id)

        elif choice == 13:
            manager.save_all()

        elif choice == 14:
            manager.load_all()
            print("Data loaded successfully.")

        elif choice == 15:
            manager.system_summary()

        elif choice == 0:
            manager.save_all()
            print("Thank you for using the system. Goodbye!")
            break

        else:
            print("Invalid choice. Please select a valid menu option.")


if __name__ == "__main__":
    main()
