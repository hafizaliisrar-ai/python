classmates=["Alice", "Bob", "Charlie", "David"]
print("class list:", classmates)

print("Total number of classmates:", len(classmates))
print("first classmate:", classmates[0])
print("last classmate:", classmates[-1])
classmates.append("Nimra")
print("Updated class list:", classmates)

name=input("Enter your name: ")
if name in classmates:
    classmates.remove(name)

else:
    print("Name not found in the class list.")

classmates.sort()
print("Sorted class list:", classmates)


teachers={"name":"Mr. Smith", "subject":"Math", "years_of_experience":10}
print("Teacher information:", teachers)

print("Subject taught by the teacher:", teachers["subject"])
print("Email of the teacher:", teachers.get("email", "Email not provided"))

teachers["experience"] = 15
print("Updated teacher information:", teachers)

teachers["room_number"] = 101
print("Final teacher information:", teachers)
teachers.pop("years_of_experience")
print("Teacher information after removing years of experience:", teachers)


roll_numbers=[101, 102, 103, 104]
directory=dict(zip(roll_numbers, classmates))
print("Student directory:", directory)