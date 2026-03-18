# grades.py

students = {"John": 70, "Kelvin": 85, "Mercy": 60}

# Average
average = sum(students.values()) / len(students)

# Highest score
top_student = max(students, key=students.get)

# Convert names to uppercase and display
for name in students:
    print(name.upper(), ":", students[name])

print("\nAverage Score:", round(average, 2))
print("Top Student:", top_student.upper(), "(", students[top_student], ")")
