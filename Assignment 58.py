def display(students):
    eligible_students = {}
    sum = 0
    for name in students.keys():
        marks = students[name]
        if  marks > 50:
            eligible_students[name] = marks
        sum += marks
    avg_marks = sum // len(students.keys())
    print(f"\nStudents with marks > 50 are:")
    for name in eligible_students:
        print(f"Name: {name}, Marks: {eligible_students[name]}")
    print(f"\nAverage marks of the class: {avg_marks}")
students = {}
print("Enter details of 5 students:")
print()
for i in range(5):
    print(f"Enter name of student no {i + 1}: ",end = " ")
    name = input()
    print(f"Enter marks of student no {i + 1}(out of 100): ",end = " ")
    marks = int(input())
    students[name] = marks
display(students)

