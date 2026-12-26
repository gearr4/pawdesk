from dataclasses import dataclass

@dataclass
class Pet:
    name: str
    age: int

    def is_senior(self) -> bool:
        return self.age > 8

max_cat = Pet("Max", 10)
print(max_cat)

def find_pet(pets: list[Pet], name: str) -> Pet | None:
    for pet in pets:
        if pet.name == name:
            return pet
    return None

pets = [Pet("Bella", 4), max_cat]
found = find_pet(pets, "Max")
if found is None:
    print("no such patient")
else:
    print(found.age)

def senior_names(pets: list[Pet]) -> list[str]:
    senior=[pet.name for pet in pets if pet.is_senior()]
    return senior

seniors=senior_names(pets)

print(seniors)