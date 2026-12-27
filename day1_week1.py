name = input("Enter student name: ")
mark = int(input("Enter your mark: "))

if mark >= 90:
    grade = "A"
elif mark >= 80:
    grade = "B"
elif mark >= 70:
    grade = "C"
elif mark >= 50:
    grade = "D"
else:
    grade = "Fail"

print("\n--- Student Result ---")
print("Name:", name)
print("Mark:", mark)
print("Grade:", grade)

if mark >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")
print("Thank you!")
