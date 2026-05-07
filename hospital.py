from doctor import Doctor
from patient import Patient
from nurse import Nurse
from reception import Reception


class Hospital:

    def __init__(self):
        self.__doctors = []
        self.__patients = []
        self.__nurses = []
        self.__receptionists = []

    # ===================== DOCTOR =====================

    def add_doctor(self, doctor):
        self.__doctors.append(doctor)
        print("Doctor added successfully.")

    def show_doctors(self):
        if not self.__doctors:
            print("No doctors found.")
        else:
            for doc in self.__doctors:
                doc.display_info()
                print("-" * 20)

    # ===================== PATIENT =====================

    def add_patient(self, patient):
        self.__patients.append(patient)
        print("Patient added successfully.")

    def show_patients(self):
        if not self.__patients:
            print("No patients found.")
        else:
            for p in self.__patients:
                p.display_info()
                print("-" * 20)

    # ===================== NURSE =====================

    def add_nurse(self, nurse):
        self.__nurses.append(nurse)
        print("Nurse added successfully.")

    def show_nurses(self):
        if not self.__nurses:
            print("No nurses found.")
        else:
            for n in self.__nurses:
                n.display_info()
                print("-" * 20)

    # ===================== RECEPTION =====================

    def add_reception(self, rec):
        self.__receptionists.append(rec)
        print("Receptionist added successfully.")

    def show_reception(self):
        if not self.__receptionists:
            print("No receptionists found.")
        else:
            for r in self.__receptionists:
                r.display_info()
                print("-" * 20)