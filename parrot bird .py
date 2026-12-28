class parrot:
    species = "bird"
    def __init__(self, name, age):
        self.name = name
        self.age = age
blue = parrot("Blue", 10)
object = parrot("Polly", 5)

print("My parrot's name is", blue.name)
print("My parrot's age is", blue.age)
print("My parrot is a", blue.species)

print("My parrot's name is", object.name)
print("My parrot's age is", object.age)
print("My parrot is a", object.species)