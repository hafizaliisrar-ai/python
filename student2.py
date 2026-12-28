class student:
    grade=10
    name="John"

    def introduce(self):
        print("Hello, i am a student")

    def details(self):
        print("My name is", self.name)
        print("I am in grade", self.grade)

ob=student()
ob.introduce()
ob.details()