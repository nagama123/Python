s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}
result = set()

for num in s1:
    if num not in s2:
        result.add(num)
print(result)

for num in s1:
    if num not in s2:
        result.add(num)
for num in s2:
    if num not in s1:
        result.add(num)
print(result)

# find unique vowles in string 
str = "Python is programming language"
vowles = ['a', 'e', 'i', 'o', 'u']
result1 = set()
for letter in str:
    if letter in vowles:
        result1.add(letter)
print(result1)
