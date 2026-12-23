#Task: Create a dictionary with Name: "Rahul", Age: 25, City: "Pune". Print the entire dictionary. 
student = {
    "Name": "Rahul", "Age": 25, "City": "Pune"}
print(student)

#Task: Print only the student name and course. 
student = {
    "Name": "Rahul", "Age": 25, "Course": "CSE"}
print(student.keys())
#print(student["Course"])

for key in student.keys():
    print(key)
for value in student.values():
    print(value)



