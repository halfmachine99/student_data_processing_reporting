# Line 1: Importing the Pandas and NumPy libraries
import pandas as pd
import numpy as np

# Line 2: Storing the students' data as a list of dictionaries
students = [
    {"Name": "Aman", "Class": "A", "Marks": 85, "City": "Delhi"},
    {"Name": "Riya", "Class": "B", "Marks": 92, "City": "Mumbai"},
    {"Name": "Kabir", "Class": "A", "Marks": 76, "City": "Delhi"},
    {"Name": "Sara", "Class": "B", "Marks": 88, "City": "Pune"},
    {"Name": "Aman", "Class": "A", "Marks": 85, "City": "Delhi"},
    {"Name": "Neha", "Class": "A", "Marks": None, "City": "Pune"},
]

# Line 3: Storing the passing marks and the subject in a tuple
passing_marks = (40, "Python")

# Line 4: Getting the unique cities using a set
cities = {student["City"] for student in students}
print("Unique cities:", cities)

# Line 5: Creating a list of student names using a list
names = [student["Name"] for student in students]
print("Student names:", names)

# Line 6: Converting the list of dictionaries into a Pandas DataFrame
df = pd.DataFrame(students)

# Line 7: Removing duplicate records
df = df.drop_duplicates()

# Line 8: Filling missing marks with the class average
df["Marks"] = df.groupby("Class")["Marks"].transform(
    lambda values: values.fillna(values.mean())
)

# Line 9: Processing the marks in numerical form using a NumPy array
marks_array = np.array(df["Marks"])
print("Marks increased by 5:", marks_array + 5)

# Line 10: Filtering students who scored 80 or more marks
high_scorers = df[df["Marks"] >= 80]
print("\nStudents with 80 or more marks:")
print(high_scorers)

# Line 11: Sorting the students by marks (highest first)
sorted_students = df.sort_values(by="Marks", ascending=False)
print("\nStudents sorted by marks:")
print(sorted_students[["Name", "Marks"]])

# Line 12: Calculating the average marks of each class
class_average = df.groupby("Class")["Marks"].mean()
print("\nClass-wise average marks:")
print(class_average)

# Line 13: Creating a Pass/Fail category and counting each
df["Result"] = np.where(df["Marks"] >= passing_marks[0], "Pass", "Fail")
result_count = df["Result"].value_counts()
print("\nPass/Fail count:")
print(result_count)

# Line 14: Creating a short summary report
print("\n--- STUDENT REPORT ---")
print("Total students:", len(df))
print("Overall average:", round(df["Marks"].mean(), 2))
print("Highest marks:", df["Marks"].max())
print("Lowest marks:", df["Marks"].min())
print("Subjects used:", passing_marks[1])