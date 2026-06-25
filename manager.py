import csv
from employee import Employee
from room import Room
from task import Task


class HousekeepingManager:
    """Manages employees, rooms, tasks, and CSV file operations."""

    def __init__(self):
        self.employees = []
        self.rooms = []
        self.tasks = []

    # ---------- Employee methods ----------

    def add_employee(self, employee):
        """Add an employee to the system."""
        self.employees.append(employee)

    def view_employees(self):
        """Display all employees."""
        if not self.employees:
            print("\nNo employees found.")
            return

        print("\n===== EMPLOYEES =====")
        for employee in self.employees:
            employee.display_info()
            print("-" * 30)

    def find_employee(self, employee_id):
        """Find an employee by employee ID."""
        for employee in self.employees:
            if employee.employee_id == employee_id:
                return employee
        return None

    def update_employee_phone(self, employee_id, new_phone):
        """Update an employee's phone number."""
        employee = self.find_employee(employee_id)
        if employee:
            employee.update_phone(new_phone)
            print("Employee phone updated successfully.")
        else:
            print("Employee not found.")

    def delete_employee(self, employee_id):
        """Delete an employee by ID."""
        employee = self.find_employee(employee_id)
        if employee:
            self.employees.remove(employee)
            print("Employee deleted successfully.")
        else:
            print("Employee not found.")

    # ---------- Room methods ----------

    def add_room(self, room):
        """Add a room to the system."""
        self.rooms.append(room)

    def view_rooms(self):
        """Display all rooms."""
        if not self.rooms:
            print("\nNo rooms found.")
            return

        print("\n===== ROOMS =====")
        for room in self.rooms:
            room.display_info()
            print("-" * 30)

    def find_room(self, room_number):
        """Find a room by room number."""
        for room in self.rooms:
            if room.room_number == room_number:
                return room
        return None

    def update_room_status(self, room_number, new_status):
        """Update a room status."""
        room = self.find_room(room_number)
        if room:
            room.update_status(new_status)
            print("Room status updated successfully.")
        else:
            print("Room not found.")

    def delete_room(self, room_number):
        """Delete a room by room number."""
        room = self.find_room(room_number)
        if room:
            self.rooms.remove(room)
            print("Room deleted successfully.")
        else:
            print("Room not found.")

    # ---------- Task methods ----------

    def add_task(self, task):
        """Add a task to the system."""
        employee = self.find_employee(task.employee_id)
        room = self.find_room(task.room_number)

        if employee is None:
            print("Cannot add task. Employee does not exist.")
            return

        if room is None:
            print("Cannot add task. Room does not exist.")
            return

        self.tasks.append(task)
        print("Task added successfully.")

    def view_tasks(self):
        """Display all tasks."""
        if not self.tasks:
            print("\nNo tasks found.")
            return

        print("\n===== TASKS =====")
        for task in self.tasks:
            task.display_info()
            print("-" * 30)

    def find_task(self, task_id):
        """Find a task by task ID."""
        for task in self.tasks:
            if task.task_id == task_id:
                return task
        return None

    def update_task_status(self, task_id, new_status):
        """Update a task status."""
        task = self.find_task(task_id)
        if task:
            task.update_status(new_status)
            print("Task status updated successfully.")
        else:
            print("Task not found.")

    def delete_task(self, task_id):
        """Delete a task by task ID."""
        task = self.find_task(task_id)
        if task:
            self.tasks.remove(task)
            print("Task deleted successfully.")
        else:
            print("Task not found.")

    # ---------- CSV file handling ----------

    def save_employees(self, filename="employees.csv"):
        """Save employee data to a CSV file."""
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            for employee in self.employees:
                writer.writerow(employee.to_list())

    def load_employees(self, filename="employees.csv"):
        """Load employee data from a CSV file."""
        try:
            with open(filename, "r") as file:
                reader = csv.reader(file)
                self.employees = []
                for row in reader:
                    if row:
                        self.employees.append(Employee.from_list(row))
        except FileNotFoundError:
            print("employees.csv not found. Starting with empty employee list.")

    def save_rooms(self, filename="rooms.csv"):
        """Save room data to a CSV file."""
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            for room in self.rooms:
                writer.writerow(room.to_list())

    def load_rooms(self, filename="rooms.csv"):
        """Load room data from a CSV file."""
        try:
            with open(filename, "r") as file:
                reader = csv.reader(file)
                self.rooms = []
                for row in reader:
                    if row:
                        self.rooms.append(Room.from_list(row))
        except FileNotFoundError:
            print("rooms.csv not found. Starting with empty room list.")

    def save_tasks(self, filename="tasks.csv"):
        """Save task data to a CSV file."""
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            for task in self.tasks:
                writer.writerow(task.to_list())

    def load_tasks(self, filename="tasks.csv"):
        """Load task data from a CSV file."""
        try:
            with open(filename, "r") as file:
                reader = csv.reader(file)
                self.tasks = []
                for row in reader:
                    if row:
                        self.tasks.append(Task.from_list(row))
        except FileNotFoundError:
            print("tasks.csv not found. Starting with empty task list.")

    def save_all(self):
        """Save all system data to CSV files."""
        self.save_employees()
        self.save_rooms()
        self.save_tasks()
        print("All data saved successfully.")

    def load_all(self):
        """Load all system data from CSV files."""
        self.load_employees()
        self.load_rooms()
        self.load_tasks()

    # ---------- Reporting ----------

    def system_summary(self):
        """Display a short system summary report."""
        completed_tasks = 0
        pending_tasks = 0

        for task in self.tasks:
            if task.is_completed():
                completed_tasks += 1
            else:
                pending_tasks += 1

        print("\n========== SYSTEM SUMMARY ==========")
        print(f"Total Employees : {len(self.employees)}")
        print(f"Total Rooms     : {len(self.rooms)}")
        print(f"Total Tasks     : {len(self.tasks)}")
        print(f"Completed Tasks : {completed_tasks}")
        print(f"Pending Tasks   : {pending_tasks}")
        print("====================================")

