from human import Human


class Doctor(Human):

    def __init__(self, name, human_id, gender, phone,
                 major, shift, salary):

        super().__init__(name, human_id, gender, phone)

        self.__major = major
        self.__shift = shift
        self.__salary = salary
        self.__patients_list = []
        self.__reports = {}

    # Getters
    def get_major(self):
        return self.__major

    def get_shift(self):
        return self.__shift

    def get_salary(self):
        return self.__salary

    # Patient Methods
    def add_patient(self, patient_name):
        self.__patients_list.append(patient_name)

    def remove_patient(self, patient_name):

        if patient_name in self.__patients_list:
            self.__patients_list.remove(patient_name)

        else:
            print("Patient not found.")

    def show_patients(self):

        if len(self.__patients_list) == 0:
            print("No patients assigned.")

        else:
            print("Patients List:")

            for patient in self.__patients_list:
                print(patient)

    # Report Methods
    def create_report(self, patient_name, report):

        self.__reports[patient_name] = report

        print("Report created successfully.")

    def update_report(self, patient_name, new_report):

        if patient_name in self.__reports:

            self.__reports[patient_name] = new_report
            print("Report updated successfully.")

        else:
            print("Report not found.")

    # Display Doctor Info
    def display_info(self):

        super().display_info()

        print(f"Major: {self.__major}")
        print(f"Shift: {self.__shift}")
        print(f"Salary: {self.__salary}")