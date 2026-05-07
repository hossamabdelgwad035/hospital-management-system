# Hospital Management System

## Project Description

A console-based Hospital Management System built with Python using core Object-Oriented Programming principles. The system allows hospital staff to register and manage doctors, patients, nurses, and receptionists through an interactive menu-driven interface.

---

## OOP Concepts Used

- **Classes and Objects** — Six classes model real-world hospital entities: `Human`, `Doctor`, `Patient`, `Nurse`, `Reception`, and `Hospital`.
- **Encapsulation** — All attributes are private (name-mangled with `__`), accessed and modified only through dedicated getters and setters.
- **Abstraction** — The `Human` base class hides the common data-collection logic, exposing only what subclasses and external code need.
- **Inheritance** — `Doctor`, `Patient`, `Nurse`, and `Reception` all inherit shared attributes and methods from `Human`, avoiding code duplication.
- **Polymorphism** — Each subclass overrides the `display_info()` method to print role-specific information while reusing the parent's version via `super()`.
- **Constructors** — Every class defines `__init__` to initialise its attributes at the time of object creation.

---

## Project Features

- Add and display doctors with their major, shift, and salary
- Add and display patients with their medical history and invoice status
- Assign doctors to patients and update medical records
- Add and display nurses with their department and shift
- Add and display receptionists with appointment scheduling and invoice creation
- Interactive menu loop with input validation

---

## Project Structure

```
hospital-management-system/
|-- human.py          # Base class for all people in the system
|-- doctor.py         # Doctor class with patient and report management
|-- patient.py        # Patient class with medical history and billing
|-- nurse.py          # Nurse class with patient assistance methods
|-- reception.py      # Receptionist class with scheduling and invoicing
|-- hospital.py       # Central system class managing all entities
|-- main.py           # Entry point with the interactive menu
|-- README.md
```

---

## How to Run the Project

**Requirements:** Python 3.x — no external libraries needed.

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/hospital-management-system.git
cd hospital-management-system

# 2. Run the program
python main.py
```

Follow the on-screen menu to add or view doctors, patients, nurses, and receptionists.

---

## Implementation

This project is implemented as a multi-file Python project.

Each class is placed in its own module to reflect real-world software organisation and separation of concerns. The `Hospital` class in `hospital.py` acts as the central controller, and `main.py` serves as the entry point with the user-facing menu.

The multi-file implementation is considered a bonus over the single-notebook approach.

---

## Author

**[Hossam Abdelgwad]**  
Python OOP Course  
GitHub: [hossamabdelgwad035](https://github.com/hossamabdelgwad035/hospital-management-system.git)
