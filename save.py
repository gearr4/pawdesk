import json

patients = [
    {"name": "Bella", "age": 4},
    {"name": "Max", "age": 10},
]

with open("patients.json", "w") as file:
    json.dump(patients, file, indent=2)

print("Saved")