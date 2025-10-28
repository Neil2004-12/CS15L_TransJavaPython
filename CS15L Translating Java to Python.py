class Dog:
    def __init__(self, name: str, age: int):
        self.dog_pangalan = name
        self.dog_age = age

    def bark(self):
        print("Woof! Woof!")

    def celebrate_birthday(self):
        self.dog_age += 1
        print(f"Happy Birthday! {self.dog_pangalan} is now {self.dog_age} years old.")

    def complete_info(self) -> str:
        return f"Dog Name: {self.dog_pangalan}, Age: {self.dog_age}"

def final_output():
    max_dog = Dog("Max", 6)
    max_dog.bark()
    max_dog.celebrate_birthday()
    dog_info = max_dog.complete_info()
    print(dog_info)

if __name__ == "__main__":
   final_output()