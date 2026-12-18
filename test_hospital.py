
from hospital import Hospital

def test_book_appointment():
    hospital = Hospital()

    result = hospital.book_appointment(
        "Rahul", "Dr. Sharma", "20-12-2026"
    )

    assert result == "Appointment booked successfully"
    assert hospital.total_appointments() == 1


def test_invalid_appointment():
    hospital = Hospital()

    result = hospital.book_appointment(
        "", "Dr. Sharma", "20-12-2026"
    )

    assert result == "Invalid appointment details"
    assert hospital.total_appointments() == 0


def test_get_appointments():
    hospital = Hospital()

    hospital.book_appointment(
        "Amit", "Dr. Verma", "21-12-2026"
    )

    appointments = hospital.get_appointments()

    assert len(appointments) == 1
    assert appointments[0]["patient"] == "Amit"
