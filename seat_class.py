import json

# ---------------- DECORATOR TO VALIDATE SEAT ASSIGNMENT ---------------- #
def validate_seat_assignment(func):
    def wrapper(self, passenger_name, seat_pref, fare_class):
        if self.booked:
            raise ValueError(f"Seat {self.seat_no} is already booked!")
        return func(self, passenger_name, seat_pref, fare_class)
    return wrapper


# ----------------------- SEAT CLASS ------------------------------------ #
class Seat:
    # lambda for fare calculation based on class
    fare_calculator = lambda self, fare_class: {
        "Economy": 3000,
        "Premium": 7000,
        "Business": 12000
    }.get(fare_class, 3000)

    def __init__(self, seat_no, seat_type):
        self.seat_no = seat_no
        self.seat_type = seat_type  # window / aisle / middle
        self.booked = False
        self.passenger = None
        self.fare = 0

    @validate_seat_assignment
    def assign_seat(self, passenger_name, seat_pref, fare_class):
        """
        Assign seat if seat matches passenger preference.
        """
        if self.seat_type != seat_pref:
            return False  # seat not matching preference

        self.booked = True
        self.passenger = passenger_name
        self.fare = self.fare_calculator(fare_class)
        return True

    def revenue_calculation(self):
        return self.fare

    def to_dict(self):
        return {
            "seat_no": self.seat_no,
            "seat_type": self.seat_type,
            "booked": self.booked,
            "passenger": self.passenger,
            "fare": self.fare
        }
