class Task:
    """Represents a housekeeping task assigned to an employee and room."""

    def __init__(self, task_id, employee_id, room_number, task_status):
        self.task_id = task_id
        self.employee_id = employee_id
        self.room_number = room_number
        self.task_status = task_status

    def display_info(self):
        """Display task details in the console."""
        print(f"Task ID     : {self.task_id}")
        print(f"Employee ID : {self.employee_id}")
        print(f"Room Number : {self.room_number}")
        print(f"Status      : {self.task_status}")

    def update_status(self, new_status):
        """Update the task status."""
        self.task_status = new_status

    def assign_employee(self, employee_id):
        """Assign the task to another employee."""
        self.employee_id = employee_id

    def assign_room(self, room_number):
        """Assign the task to another room."""
        self.room_number = room_number

    def is_completed(self):
        """Return True if the task is completed."""
        return self.task_status.lower() == "completed"

    def to_list(self):
        """Convert task object to list for CSV storage."""
        return [
            self.task_id,
            self.employee_id,
            self.room_number,
            self.task_status,
        ]

    @staticmethod
    def from_list(data):
        """Create a Task object from CSV row data."""
        return Task(data[0], data[1], data[2], data[3])

