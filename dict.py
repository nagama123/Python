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
#4. Remove a Key 
employee.pop("exp")
print(employee)
#5. Update a Dictionary 
employee["salary"] = 60000
print(employee)

#6. Task: Check whether "salary" exists. 
if "salary" in employee.keys():
    print("salary key exists") 

#7. Print All Keys and Values 
#Task: Use a for loop to print every key and value. 
for key,value in employee.items():
    print(key,value)

#8. Count Character Frequency 
#Task: Count occurrences of each character

text = "programming" #
count_char = {}
for s in text:
    if s not in count_char:
        count_char[s] = 1
    elif s in count_char:
        count_char[s] += 1 #count_char[s]+1
print(count_char)

#9. Count Word Frequency 
#Task: Count occurrences of each word. 

sentence = "python sql python azure sql python" 
words = sentence.split()
print(words)
count_word = {}
for s in words:
    if s not in count_word:
        count_word[s] = 1
    elif s in count_word:
        count_word[s] += 1
print(count_word)

#10. Find the Maximum Value 
#Task: Find the subject with the highest marks. 

marks = {"Math": 85, "English": 78, "Science": 92} #op - science - 92
max = 0
subject = ""
for key,value in marks.items():
    if value > max:
        max = value
        subject = key
      
print("Subject name:",subject)
print("Highest Marks:", max)
    
#11. Sum Dictionary Values 
#Task: Calculate total sales without using sum(). 
sales = {"Monday": 1000, "Tuesday": 1500, "Wednesday": 2000} 
sum = 0
for s in sales.values():
    sum = sum + s
print(sum)

#12. Merge Two Dictionaries 
#Task: Merge both dictionaries. 

dict1 = {"a": 10, "b": 20} 
dict2 = {"c": 30, "d": 40} 
dict1.update(dict2)
print(dict1)

#13. Find Common Keys 
#Task: Find keys present in both dictionaries. 

dict1 = {"a": 10, "b": 20, "c": 30} 
dict2 = {"b": 40, "c": 50, "d": 60} 
common = set()
for key in dict1.keys():
    if key in dict2.keys():
        common.add(key)
print(common)

#14. Filter Dictionary Values 
#Task: Create a new dictionary with salaries above 50000. 

employees = {"Amit": 45000, "Raj": 60000, "Priya": 75000, "Sam": 40000} 
high_salary = {}
low_salary = {}
for key,value in employees.items():
    if value > 50000 and key not in high_salary:
        high_salary[key] = value
    elif value < 50000 and key not in low_salary:
        low_salary[key] = value
print(high_salary)
print(low_salary)

#15. Reverse Keys and Values 
#Task: Swap keys and values. 

data = {"a": 1, "b": 2, "c": 3} 
reverse = {}
for key,value in data.items():
    reverse[value] = key
print(reverse)

# 16. Group Numbers into Even and Odd 
# Task: Create a dictionary containing separate even and odd lists. 

numbers = [1, 2, 3, 4, 5, 6, 7, 8] 
group = {'even':[],
         'odd':[]
        }
for num in numbers:
    if num % 2 == 0:
        group["even"].append(num)
    else:
        group["odd"].append(num)
print(group)

# 17. Nested Dictionary 
# Task: Print names of students scoring above 80. 

students = {101: {"name": "Amit", "marks": 85}, 
            102: {"name": "Raj", "marks": 92}, 
            103: {"name": "Priya", "marks": 78}} 
score = []
for key,value in students.items():
    for student in value:
        if value["marks"] > 80 and value["name"] not in score:
            score.append(value["name"])
print(score)

# 18. Remove Duplicate Values 
# Task: Remove entries with duplicate values, keeping first occurrence. 
#Expected output: {'a': 10, 'b': 20, 'd': 30} 

data = {"a": 10, "b": 20, "c": 10, "d": 30, "e": 20}   
output = {}
for key,value in data.items():
    if value not in output.values():
        output[key] = value
print(output) 

# Create a Dictionary from Two Lists 
# Task: Combine both lists into a dictionary. 
# Expected output: {'id': 101, 'name': 'Amit', 'salary': 50000} 

columns = ["id", "name", "salary"] 
values = [101, "Amit", 50000]
result = {}
for i in range(len(columns)):
    result[columns[i]] = values[i]
print(result)
    













