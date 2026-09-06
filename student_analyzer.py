# Student Analyzer

# Student Information
Student_Name = input("Student Name: ")
Student_Name = Student_Name.strip()
Student_Name = Student_Name.title()

Student_Name = Student_Name.split()
initials = ""

for i in Student_Name:
    initials = initials + i[0]

Student_Name = " ".join(Student_Name)

Age = int(input("Age: "))
Course = input("Course: ")
College_Name = input("College Name: ")

# Enrollment Status
Enrolled = input("Enrolled: ")
Enrolled = Enrolled.lower()

if Enrolled == "true":
    Enrolled = True
else:
    Enrolled = False

# Student Marks
marks = {
    "Python": 85,
    "SQL": 72,
    "Statistics": 91
}

# Subject Search
Subject = input("Enter Subject Name: ")
Subject = Subject.strip().lower()

found = False

for i in marks:
    if Subject == i.lower():
        print(f"{i} Marks: {marks.get(i)}")
        found = True

if found == False:
    print("Subject is not present")

# Total Marks
total_marks = 0

for i in marks.values():
    total_marks = total_marks + i

# Average Marks
Average_marks = total_marks / len(marks)

# Highest Marks
Highest_marks = 0

for i in marks.values():
    if i > Highest_marks:
        Highest_marks = i

# Lowest Marks
Lowest_marks = list(marks.values())[0]

for i in marks.values():
    if i < Lowest_marks:
        Lowest_marks = i

# Top Subject
Top_Subject = list(marks.keys())[0]
Top_marks = list(marks.values())[0]

for i, j in marks.items():
    if j > Top_marks:
        Top_Subject = i
        Top_marks = j

# Grade
if Average_marks >= 90:
    Grade = "A"
elif Average_marks >= 80:
    Grade = "B"
elif Average_marks >= 70:
    Grade = "C"
elif Average_marks >= 60:
    Grade = "D"
else:
    Grade = "Fail"

# Student Status
if Average_marks >= 60 and Enrolled:
    Status = "Pass"
else:
    Status = "Not Eligible"

# Final Student Report
print("\n----- Student Report -----")
print(f"Hello {Student_Name}")
print(f"Initials: {initials}")
print(f"Age: {Age}")
print(f"Course: {Course}")
print(f"College: {College_Name}")
print(f"Currently Enrolled: {Enrolled}")
print(f"\nTotal Marks: {total_marks}")
print(f"Average Marks: {Average_marks:.2f}")
print(f"Highest Marks: {Highest_marks}")
print(f"Lowest Marks: {Lowest_marks}")
print(f"Top Subject: {Top_Subject}")
print(f"Top Marks: {Top_marks}")
print(f"Grade: {Grade}")
print(f"Status: {Status}")
