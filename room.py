class Room:
    """Represents a hotel room."""

    def __init__(self, room_number, room_type, status):
        self.room_number = room_number
        self.room_type = room_type
        self.status = status

    def display_info(self):
        """Display room details in the console."""
        print(f"Room Number : {self.room_number}")
        print(f"Room Type   : {self.room_type}")
        print(f"Status      : {self.status}")

    def update_status(self, new_status):
        """Update the room cleaning status."""
        self.status = new_status

    def update_room_type(self, new_type):
        """Update the room type."""
        self.room_type = new_type

    def is_clean(self):
        """Return True if the room is marked as clean."""
        return self.status.lower() == "clean"

    def to_list(self):
        """Convert room object to list for CSV storage."""
        return [self.room_number, self.room_type, self.status]

    @staticmethod
    def from_list(data):
        """Create a Room object from CSV row data."""
        return Room(data[0], data[1], data[2])

