#. Lists — Remove all duplicate values from a list while preserving the original order. 
# [1,2,1,4,6,7,2,8,3,1,3] -->1,2,4,6,7,8,3
 
list2 = [1,2,1,4,6,7,2,8,3,1,3]  
deduplicate = list()
for num in list2:
    if num not in deduplicate:
        deduplicate.append(num)
print("deduplicate:",deduplicate)

# Reverse a list without using reverse() or slicing with [::-1].
list3 =[1,2,4,6,7,8,3]
reverselist = []
for i in range(len(list3) -1,-1,-1):
    reverselist.append(list3[i])
print("Reverselist:",reverselist)

