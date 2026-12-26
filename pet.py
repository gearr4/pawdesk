from dataclasses import dataclass

@dataclass
class Pet:
    name: str
    age: int

    def is_senior(self):
        return self.age > 8

max_cat = Pet("Max", 10)
print(max_cat)

@dataclass
class appointment:
    pet:Pet
    time:str
    fee: int =60

    def summary(self):
        return f"{self.pet.name} at {self.time}, fee is {self.fee}"

visit = appointment(max_cat, "10:30")
print(visit.summary())