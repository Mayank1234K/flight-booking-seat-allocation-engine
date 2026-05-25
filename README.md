# Flight Booking & Seat Allocation Engine

## Objective
Process flight bookings, validate records, allocate seats, and generate reports.

## Validation Rules
- Flight must exist
- seats_booked must be > 0
- booking_date must be valid

## Seat Allocation
- If seats_booked <= available seats → CONFIRMED
- If seats_booked > available seats → WAITLIST

## Outputs
1. booking_status_report.csv
2. flight_seat_summary.csv

---

## Project Structure

```text
flight_booking_engine/

 ## Features
- Flight validation
- Seat allocation
- Waitlist handling
- CSV report generation
- Unit testing