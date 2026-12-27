print("===== STUDENT PERFORMANCE ANALYSIS =====")

name = input("Enter student name: ")
roll_no = input("Enter roll number: ")

subjects = ["Python", "Mathematics", "Computer Science", "English", "Statistics"]
marks = []

for subject in subjects:
    mark = float(input(f"Enter marks in {subject}: "))
    marks.append(mark)

total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

print("\n===== PERFORMANCE REPORT =====")
print("Student Name:", name)
print("Roll Number:", roll_no)
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Highest Mark:", highest)
print("Lowest Mark:", lowest)
print("Grade:", grade)

print("\nSubject-wise Performance:")
for i in range(len(subjects)):
    print(subjects[i], ":", marks[i])

if average >= 50:
    print("Result: PASS")
else:
    print("Result: NEEDS IMPROVEMENT")
