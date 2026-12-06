def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= 40:
        return "E"
    else:
        return "F"


print("STUDENT GRADE CALCULATOR")

name = input("Enter student name: ")

subjects = ["Python", "AI", "Mathematics", "DBMS", "Statistics"]
marks = []

for subject in subjects:
    while True:
        try:
            mark = float(input(f"Enter {subject} marks: "))
            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Enter marks between 0 and 100")
        except ValueError:
            print("Enter a valid number")

total = sum(marks)
percentage = total / len(marks)

if all(mark >= 35 for mark in marks):
    result = "PASS"
    grade = calculate_grade(percentage)
else:
    result = "FAIL"
    grade = "F"

print("\n----- STUDENT RESULT -----")
print("Name:", name)
print("Total:", total, "/ 500")
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
print("Result:", result)
