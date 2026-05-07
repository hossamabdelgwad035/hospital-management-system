from human import Human


class Patient(Human):

    def __init__(self, name, human_id, gender, phone,
                 medical_history, invoice_status):

        super().__init__(name, human_id, gender, phone)

        self.__medical_history = medical_history
        self.__invoice_status = invoice_status
        self.__doctor_assigned = None

    # Getters
    def get_medical_history(self):
        return self.__medical_history

    def get_invoice_status(self):
        return self.__invoice_status

    def get_doctor_assigned(self):
        return self.__doctor_assigned

    # Setters
    def update_medical_history(self, new_history):
        self.__medical_history = new_history

    def pay_invoice(self):
        self.__invoice_status = "Paid"

    def assign_doctor(self, doctor_name):
        self.__doctor_assigned = doctor_name

    # Display Patient Info
    def display_info(self):

        super().display_info()

        print(f"Medical History: {self.__medical_history}")
        print(f"Invoice Status: {self.__invoice_status}")
        print(f"Doctor Assigned: {self.__doctor_assigned}")