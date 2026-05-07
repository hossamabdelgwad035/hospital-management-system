from hospital import Hospital
from doctor import Doctor
from patient import Patient
from nurse import Nurse
from reception import Reception


hospital = Hospital()


while True:

    print("\n===== Hospital Management System =====")
    print("1. Add Doctor")
    print("2. Add Patient")
    print("3. Add Nurse")
    print("4. Add Reception")
    print("5. Show Doctors")
    print("6. Show Patients")
    print("7. Show Nurses")
    print("8. Show Reception")
    print("9. Exit")

    choice = input("Enter choice: ")

    # ================= DOCTOR =================
    if choice == "1":

        name = input("Name: ")
        doc_id = input("ID: ")
        gender = input("Gender: ")
        phone = input("Phone: ")
        major = input("Major: ")
        shift = input("Shift: ")
        salary = input("Salary: ")

        doctor = Doctor(name, doc_id, gender, phone, major, shift, salary)
        hospital.add_doctor(doctor)

    # ================= PATIENT =================
    elif choice == "2":

        name = input("Name: ")
        pid = input("ID: ")
        gender = input("Gender: ")
        phone = input("Phone: ")
        history = input("Medical History: ")
        invoice = input("Invoice Status: ")

        patient = Patient(name, pid, gender, phone, history, invoice)
        hospital.add_patient(patient)

    # ================= NURSE =================
    elif choice == "3":

        name = input("Name: ")
        nid = input("ID: ")
        gender = input("Gender: ")
        phone = input("Phone: ")
        department = input("Department: ")
        shift = input("Shift: ")
        salary = input("Salary: ")

        nurse = Nurse(name, nid, gender, phone, department, shift, salary)
        hospital.add_nurse(nurse)

    # ================= RECEPTION =================
    elif choice == "4":

        name = input("Name: ")
        rid = input("ID: ")
        gender = input("Gender: ")
        phone = input("Phone: ")
        shift = input("Shift: ")
        salary = input("Salary: ")

        rec = Reception(name, rid, gender, phone, shift, salary)
        hospital.add_reception(rec)

    # ================= SHOW DATA =================
    elif choice == "5":
        hospital.show_doctors()

    elif choice == "6":
        hospital.show_patients()

    elif choice == "7":
        hospital.show_nurses()

    elif choice == "8":
        hospital.show_reception()

    # ================= EXIT =================
    elif choice == "9":
        print("Exiting system...")
        break

    else:
        print("Invalid choice, try again.")