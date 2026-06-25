class Employee:
    """Represents a housekeeping employee."""

    def __init__(self, employee_id, name, position, phone):
        self.employee_id = employee_id
        self.name = name
        self.position = position
        self.phone = phone

    def display_info(self):
        """Display employee details in the console."""
        print(f"Employee ID : {self.employee_id}")
        print(f"Name        : {self.name}")
        print(f"Position    : {self.position}")
        print(f"Phone       : {self.phone}")

    def update_phone(self, new_phone):
        """Update the employee phone number."""
        self.phone = new_phone

    def update_position(self, new_position):
        """Update the employee position."""
        self.position = new_position

    def to_list(self):
        """Convert employee object to list for CSV storage."""
        return [self.employee_id, self.name, self.position, self.phone]

    @staticmethod
    def from_list(data):
        """Create an Employee object from CSV row data."""
        return Employee(data[0], data[1], data[2], data[3])

