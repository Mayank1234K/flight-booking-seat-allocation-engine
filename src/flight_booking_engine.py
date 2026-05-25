import pandas as pd
from datetime import datetime
import os


def load_flights(flight_file):

    flights_df = pd.read_csv(flight_file)

    flight_capacity = {}

    for _, row in flights_df.iterrows():

        flight_capacity[str(row["flight_id"])] = int(
            row["seat_capacity"]
        )

    return flight_capacity


def process_bookings(flight_file, booking_file):

    flights = load_flights(flight_file)

    bookings_df = pd.read_csv(booking_file)

    booking_results = []

    remaining_seats = flights.copy()

    # Process bookings
    for _, row in bookings_df.iterrows():

        flight_id = str(row["flight_id"])

        # Rule 1: Flight must exist
        if flight_id not in flights:
            continue

        # Rule 2: seats_booked > 0
        try:
            seats_booked = int(row["seats_booked"])

            if seats_booked <= 0:
                continue

        except:
            continue

        # Rule 3: booking_date valid
        try:
            datetime.strptime(
                str(row["booking_date"]),
                "%Y-%m-%d"
            )

        except:
            continue

        available = remaining_seats[flight_id]

        # Seat Allocation Logic
        if seats_booked <= available:

            status = "CONFIRMED"

            remaining_seats[flight_id] -= seats_booked

        else:
            status = "WAITLIST"

        booking_results.append({

            "booking_id": row["booking_id"],
            "flight_id": flight_id,
            "user_id": row["user_id"],
            "seats_booked": seats_booked,
            "booking_date": row["booking_date"],
            "booking_status": status

        })

    # Create booking report
    booking_df = pd.DataFrame(booking_results)

    # Create summary report
    summary_rows = []

    for flight_id, remaining in remaining_seats.items():

        total = flights[flight_id]

        booked = total - remaining

        summary_rows.append({

            "flight_id": flight_id,
            "total_seats": total,
            "booked_seats": booked,
            "remaining_seats": remaining

        })

    summary_df = pd.DataFrame(summary_rows)

    # Create outputs folder
    os.makedirs("outputs", exist_ok=True)

    # Save reports
    booking_df.to_csv(
        "outputs/booking_status_report.csv",
        index=False
    )

    summary_df.to_csv(
        "outputs/flight_seat_summary.csv",
        index=False
    )

    return booking_df, summary_df


if __name__ == "__main__":

    booking_df, summary_df = process_bookings(
        "data/flights.csv",
        "data/flight_bookings.csv"
    )

    print("\nBooking Status Report")
    print(booking_df)

    print("\nFlight Seat Summary")
    print(summary_df)