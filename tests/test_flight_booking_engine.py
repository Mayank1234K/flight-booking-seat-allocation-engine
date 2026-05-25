import unittest

from src.flight_booking_engine import process_bookings


class TestFlightBookingEngine(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.booking_df, cls.summary_df = process_bookings(
            "data/flights.csv",
            "data/flight_bookings.csv"
        )

    def test_invalid_flight_rejected(self):

        self.assertFalse(
            (self.booking_df["flight_id"] == "F006").any()
        )

    def test_negative_seats_rejected(self):

        self.assertFalse(
            (self.booking_df["seats_booked"] <= 0).any()
        )

    def test_seat_allocation(self):

        confirmed = self.booking_df[
            self.booking_df["booking_status"] == "CONFIRMED"
        ]

        self.assertTrue(len(confirmed) > 0)

    def test_waitlist_logic(self):

        waitlist = self.booking_df[
            self.booking_df["booking_status"] == "WAITLIST"
        ]

        self.assertTrue(len(waitlist) > 0)

    def test_remaining_seats_calculation(self):

        for _, row in self.summary_df.iterrows():

            expected = (
                row["total_seats"] - row["booked_seats"]
            )

            self.assertEqual(
                row["remaining_seats"],
                expected
            )


if __name__ == "__main__":
    unittest.main()