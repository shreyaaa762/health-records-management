"""Health Records Management System
Academic Python Project
"""

import json
import os

FILE_NAME = "health_records.json"


def load_records():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_records(records):
    with open(FILE_NAME, "w") as file:
        json.dump(records, file, indent=4)


def add_patient(records):
    patient = {
        "id": len(records) + 1,
        "name": input("Enter demo patient name: "),
        "age": input("Enter age: "),
        "gender": input("Enter gender: "),
        "blood_group": input("Enter blood group: "),
        "medical_history": input("Enter fictional medical note: ")
    }

    records.append(patient)
    save_records(records)
    print("Patient added successfully!")


def view_patients(records):
    if not records:
        print("No patient records found.")
        return

    for patient in records:
        print("\nPatient ID:", patient["id"])
        print("Name:", patient["name"])
        print("Age:", patient["age"])
        print("Gender:", patient["gender"])
        print("Blood Group:", patient["blood_group"])
        print("Medical Note:", patient["medical_history"])


def main():
    records = load_records()

    while True:
        print("\n===== HEALTH RECORDS MANAGEMENT =====")
        print("1. Add Patient")
        print("2. View Patients")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_patient(records)
        elif choice == "2":
            view_patients(records)
        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
