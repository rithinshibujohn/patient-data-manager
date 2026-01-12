import csv
import re
from datetime import datetime
import logging

logging.basicConfig(filename="error_report.txt", level=logging.ERROR)

DIAGNOSES = ["Hypertension", "Diabetes", "Asthma", "Migraine", "Arthritis", "Other"]

patients = []

# ---------------- VALIDATIONS ---------------- #

def validate_patient(patient):
    errors = []

    if not re.match(r"^P\d{3}$", patient["patient_id"]):
        errors.append("Invalid Patient ID")

    if not re.match(r"^[A-Za-z ]{2,50}$", patient["name"]):
        errors.append("Invalid Name")

    try:
        age = int(patient["age"])
        if age < 0 or age > 120:
            errors.append("Invalid Age")
    except:
        errors.append("Age must be a number")

    if patient["diagnosis"] not in DIAGNOSES:
        errors.append("Invalid Diagnosis")

    try:
        date = datetime.strptime(patient["admission_date"], "%Y-%m-%d")
        if date > datetime.now():
            errors.append("Future Admission Date")
    except:
        errors.append("Invalid Date Format")

    return errors

# ---------------- FILE LOAD ---------------- #

def load_csv():
    try:
        with open("patients.csv", newline="") as file:
            reader = csv.DictReader(file, delimiter=",")

            for row in reader:
                if row.get("patient_id") is None:
                    values = list(row.values())[0].split(",")

                    row = {
                        "patient_id": values[0],
                        "name": values[1],
                        "age": values[2],
                        "diagnosis": values[3],
                        "admission_date": values[4],
                    }

                errors = validate_patient(row)

                if errors:
                    logging.error(f"{row} -> {errors}")
                else:
                    patients.append(row)

    except FileNotFoundError:
        print("patients.csv not found")


# ---------------- MENU FUNCTIONS ---------------- #

def add_patient():
    patient = {
        "patient_id": input("Patient ID: "),
        "name": input("Name: "),
        "age": input("Age: "),
        "diagnosis": input("Diagnosis: "),
        "admission_date": input("Admission Date (YYYY-MM-DD): ")
    }

    errors = validate_patient(patient)
    if errors:
        print("Errors:", errors)
        logging.error(f"{patient} -> {errors}")
    else:
        patients.append(patient)
        print("Patient added successfully")

def view_patients():
    for p in patients:
        print(p)

def search_patient():
    pid = input("Enter Patient ID: ")
    for p in patients:
        if p["patient_id"] == pid:
            print(p)
            return
    print("Patient not found")

def update_patient():
    pid = input("Patient ID to update: ")
    for p in patients:
        if p["patient_id"] == pid:
            p["name"] = input("New Name: ")
            print("Updated successfully")
            return
    print("Patient not found")

def delete_patient():
    pid = input("Patient ID to delete: ")
    global patients
    patients = [p for p in patients if p["patient_id"] != pid]
    print("Deleted if existed")

def export_csv():
    with open("valid_patients.csv", "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["patient_id", "name", "age", "diagnosis", "admission_date"]
        )
        writer.writeheader()
        writer.writerows(patients)
    print("Exported successfully")

# ---------------- MENU LOOP ---------------- #

def menu():
    load_csv()
    while True:
        print("""
1. Add Patient
2. View Patients
3. Search Patient
4. Update Patient
5. Delete Patient
6. Export to CSV
7. Exit
        """)
        choice = input("Choose: ")

        if choice == "1":
            add_patient()
        elif choice == "2":
            view_patients()
        elif choice == "3":
            search_patient()
        elif choice == "4":
            update_patient()
        elif choice == "5":
            delete_patient()
        elif choice == "6":
            export_csv()
        elif choice == "7":
            break
        else:
            print("Invalid choice")

menu()
