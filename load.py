import json

try:
    with open("patients.json") as file:
        patients = json.load(file)
except FileNotFoundError:
    print("No file yet, starting with an empty list")
    patients = []

print(patients)