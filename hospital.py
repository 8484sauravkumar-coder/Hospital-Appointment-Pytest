
class Hospital:
    def __init__(self):
        self.appointments = []

    def book_appointment(self, patient, doctor, date):
        if not patient or not doctor or not date:
            return "Invalid appointment details"

        appointment = {
            "patient": patient,
            "doctor": doctor,
            "date": date
        }

        self.appointments.append(appointment)

        return "Appointment booked successfully"

    def get_appointments(self):
        return self.appointments

    def total_appointments(self):
        return len(self.appointments)
