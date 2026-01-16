# Student Marks Analyzer

name = input("Enter student name: ")

subjects = int(input("Enter number of subjects: "))
total = 0

for i in range(subjects):
    marks = int(input(f"Enter marks for subject {i+1}: "))
    total += marks

average = total / subjects

if average >= 90:
    grade = "A+"
elif average >= 75:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 40:
    grade = "C"
else:
    grade = "Fail"

print("\n--- Result ---")
print("Name:", name)
print("Total Marks:", total)
print("Average:", average)
print("Grade:", grade)
