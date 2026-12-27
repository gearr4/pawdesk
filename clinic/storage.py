import json

def load_patients(filename: str) -> list[dict]:
    try:
        with open(filename) as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_patients(patients: list[dict], filename: str) -> None:
    with open(filename, "w") as file:
        json.dump(patients, file, indent=2)