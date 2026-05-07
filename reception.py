from human import Human


class Reception(Human):

    def __init__(self, name, human_id, gender, phone,
                 shift, salary):

        super().__init__(name, human_id, gender, phone)

        self.__shift = shift
        self.__salary = salary
        self.__appointments = []
        self.__invoices = {}

    # Getters
    def get_shift(self):
        return self.__shift

    def get_salary(self):
        return self.__salary

    # Reception Methods
    def add_patient(self, patient_name):
        print(f"Patient {patient_name} added to system.")

    def schedule_appointment(self, patient_name, doctor_name, date):

        appointment = {
            "patient": patient_name,
            "doctor": doctor_name,
            "date": date
        }

        self.__appointments.append(appointment)

        print("Appointment scheduled successfully.")

    def create_invoice(self, patient_name, amount):

        self.__invoices[patient_name] = amount

        print("Invoice created successfully.")

    def show_appointments(self):

        if len(self.__appointments) == 0:
            print("No appointments.")

        else:
            for app in self.__appointments:
                print(app)

    # Display Reception Info
    def display_info(self):

        super().display_info()

        print(f"Shift: {self.__shift}")
        print(f"Salary: {self.__salary}")