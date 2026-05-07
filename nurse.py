from human import Human


class Nurse(Human):

    def __init__(self, name, human_id, gender, phone,
                 department, shift, salary):

        super().__init__(name, human_id, gender, phone)

        self.__department = department
        self.__shift = shift
        self.__salary = salary

    # Getters
    def get_department(self):
        return self.__department

    def get_shift(self):
        return self.__shift

    def get_salary(self):
        return self.__salary

    # Nurse Methods
    def assist_patient(self, patient_name):
        print(f"Nurse is assisting patient {patient_name}")

    def check_vitals(self, patient_name):
        print(f"Checking vitals for {patient_name}")

    # Display Nurse Info
    def display_info(self):

        super().display_info()

        print(f"Department: {self.__department}")
        print(f"Shift: {self.__shift}")
        print(f"Salary: {self.__salary}")