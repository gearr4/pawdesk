patients = [
    {"name": "Bella", "species": "dog", "age": 4},
    {"name": "Max", "species": "cat", "age": 10},
    {"name": "Luna", "species": "rabbit", "age": 2},
    {"name": "Rocky", "species": "dog", "age": 11},
]

total =0

comp=[pet["name"] for pet in patients if pet["age"] > 8]

print(comp)

norepeat={pet["species"] for pet in patients}

print(norepeat)


for pet in patients:
    total=total+pet["age"]

average = total/len(patients)

print(average)