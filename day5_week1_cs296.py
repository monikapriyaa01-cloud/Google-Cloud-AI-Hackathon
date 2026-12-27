print("===== BASELINE SKILL ASSESSMENT =====")

student_name = input("Enter student name: ")
department = input("Enter department: ")

skills = [
    "Python Programming",
    "Logical Reasoning",
    "Problem Solving",
    "Data Literacy",
    "Programming Fundamentals"
]

scores = []

print("\nRate your current skill level from 0 to 100.")

for skill in skills:

    while True:
        score = float(input(skill + ": "))

        if 0 <= score <= 100:
            scores.append(score)
            break
        else:
            print("Invalid score! Enter a value between 0 and 100.")

total = sum(scores)
average = total / len(scores)

highest_score = max(scores)
lowest_score = min(scores)

strongest_skill = skills[scores.index(highest_score)]
improvement_area = skills[scores.index(lowest_score)]

print("\n===== BASELINE ASSESSMENT REPORT =====")

print("Student Name:", student_name)
print("Department:", department)

for i in range(len(skills)):
    print(skills[i], ":", scores[i], "/100")

print("\nTotal Score:", total)
print("Average Score:", round(average, 2))

print("Strongest Skill:", strongest_skill)
print("Area for Improvement:", improvement_area)

if average >= 80:
    print("Performance Level: Excellent")
elif average >= 60:
    print("Performance Level: Good")
elif average >= 40:
    print("Performance Level: Average")
else:
    print("Performance Level: Beginner")

print("\n===== LEARNING RECOMMENDATIONS =====")

for i in range(len(skills)):
    if scores[i] < 50:
        print("Focus more on:", skills[i])

print("\nBaseline assessment completed!")
print("Save this report as your Week 1 evidence.")
