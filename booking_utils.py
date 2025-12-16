import csv
import json
import pandas as pd
import matplotlib.pyplot as plt


# --------------------- SAVE BOOKING MANIFEST --------------------------- #


# ------------------------ SAVE REVENUE DATA ---------------------------- #
def save_revenue(seats, filename="revenue_data.json"):
    revenue = sum([s.fare for s in seats])

    with open(filename, "w") as f:
        json.dump({"total_revenue": revenue}, f, indent=4)


# -------------------------- SEAT MAP VISUAL ---------------------------- #
def visualize_seat_map(seats):
    df = pd.DataFrame([s.to_dict() for s in seats])
    print(df)

    # reshape into 3 rows x 4 columns (12 seats)
    plt.figure(figsize=(6, 4))
    plt.title("Seat Booking Map (1 = Booked, 0 = Empty)")
    plt.imshow(df["booked"].astype(int).values.reshape(3, 4), cmap="Blues")
    plt.colorbar()
    plt.show()


# ------------------------ REVENUE PIE CHART ---------------------------- #
def revenue_pie_chart(seats):
    df = pd.DataFrame([s.to_dict() for s in seats])

    class_counts = df.groupby(df["fare"])["fare"].count()

    plt.figure(figsize=(6, 6))
    plt.title("Revenue Distribution by Fare")
    plt.pie(class_counts, labels=class_counts.index, autopct="%1.1f%%")
    plt.show()
