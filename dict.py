#Task: Create a dictionary with Name: "Rahul", Age: 25, City: "Pune". Print the entire dictionary. 
student = {
    "Name": "Rahul", "Age": 25, "City": "Pune"}
print(student)

#Task: Print only the student name and course. 
student = {
    "Name": "Rahul", "Age": 25, "Course": "CSE"}
#print(student)
#print(student["Course"])

for key in student.keys():
    print(key)
for value in student.values():
    print(value)

#print(student.items())
for key,value in student.items():
    print(key,value)

print(student)

#Task: Add "department": "IT". 
employee = {"name": "John", "salary": 50000} 
employee["Department"] = "IT"
print(employee)

employee.update({"exp":"4", "city":"Banglore"})
print(employee)
employee.pop("exp")
print(employee)
employee["salary"] = 60000
print(employee)








