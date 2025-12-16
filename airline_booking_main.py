from seat_class import Seat
from booking_utils import save_manifest, save_revenue, visualize_seat_map, revenue_pie_chart


# ----------------------- OPTIMIZATION LOGIC ---------------------------- #
def optimize_layout(seats, passengers):
    """
    Assign window → aisle → middle to maximize satisfaction & revenue.
    """
    for passenger in passengers:
        name, pref, fare_class = passenger

        # list comprehension for free seats
        free_seats = [s for s in seats if not s.booked]

        for seat in free_seats:
            try:
                # try assigning
                if seat.assign_seat(name, pref, fare_class):
                    break
            except ValueError as err:
                print(err)


# ------------------------------- MAIN --------------------------------- #
def main():
    # create 12 seats
    seats = [
        Seat("1A", "window"), Seat("1B", "middle"), Seat("1C", "aisle"), Seat("1D", "window"),
        Seat("2A", "window"), Seat("2B", "middle"), Seat("2C", "aisle"), Seat("2D", "window"),
        Seat("3A", "window"), Seat("3B", "middle"), Seat("3C", "aisle"), Seat("3D", "window")
    ]

    # sample passenger input
    passengers = [
        ("Ravi", "window", "Business"),
        ("Sneha", "aisle", "Premium"),
        ("Aman", "window", "Economy"),
        ("Neha", "middle", "Economy")
    ]

    optimize_layout(seats, passengers)

    save_manifest(seats)
    save_revenue(seats)

    visualize_seat_map(seats)
    revenue_pie_chart(seats)

    print("\nBooking Complete! Check CSV and JSON files.")


if __name__ == "__main__":
    main()
