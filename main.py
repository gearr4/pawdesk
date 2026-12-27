from clinic.models import Pet
from clinic.pricing import visit_cost
from clinic.storage import load_patients, save_patients

bella = Pet("Bella", 4)
print(visit_cost(60, vaccines=2))

patients = load_patients("clinic.json")
patients.append({"name": bella.name, "age": bella.age})
save_patients(patients, "clinic.json")
print(len(patients), "patients on file")