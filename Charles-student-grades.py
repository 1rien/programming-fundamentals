# Charles Quadras, 001000847

studentData = []

while True:
    name = input("Enter student name: ")
    if name.lower() == "exit":
        break
    grade = input("Enter student grade: ")
    student = [name, grade]
    studentData.append(student)

print("")
print("Output Results:")
for student in studentData:
    print(student[0]+" - Grade: "+student[1])

# code looks good, everything is in place 
