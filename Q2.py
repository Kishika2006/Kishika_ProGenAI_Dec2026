# Q2 - Student Marks Analysis

student_marks = [78, 35, 92, 40, 61]

# Convert the list into a tuple
marks_tuple = tuple(student_marks)

# Display collections and their data types
print("Student Marks Analysis")
print("----------------------")

print("Marks List:", student_marks)
print("List Data Type:", type(student_marks))

print("\nMarks Tuple:", marks_tuple)
print("Tuple Data Type:", type(marks_tuple))

# Find the highest and lowest marks
print("\nHighest Marks:", max(student_marks))
print("Lowest Marks:", min(student_marks))

# Count students who scored at least 40
passed_students = student_marks.count(40) + sum(mark > 40 for mark in student_marks)
print("Students Scoring At Least 40:", passed_students)

# Check whether all marks are within 0 to 100
valid_marks = all(0 <= mark <= 100 for mark in student_marks)
print("Are All Marks Valid?", valid_marks)

# Demonstrate mutability
student_marks[0] = 85
print("\nUpdated List:", student_marks)

# Tuple elements cannot be changed
# marks_tuple[0] = 85  # This produces a TypeError because tuples are immutable.