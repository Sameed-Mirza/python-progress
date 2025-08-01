student_attendance = {"Rolf": 98, "Sam": 85, "Bob": 96, "Anne": 100}

print(list(student_attendance.items()))

for student, attendance in student_attendance.items():
    print(f"{student}: {attendance}")


people = [( "Bob", 42, "Mechanic"), ("James", 24, "Artist"),("Harry", 32, "Lecturer")]

for name, age, profession in people:
    print(f"Name:{name}, Age: {age}, Profession: {profession}")

