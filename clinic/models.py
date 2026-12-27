from dataclasses import dataclass

@dataclass
class Pet:
    name: str
    age: int

    def is_senior(self):
        return self.age > 8

if __name__ == "__main__":
    print("Testing models...")