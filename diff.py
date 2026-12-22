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