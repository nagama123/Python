#2. Lists — Write a function that returns the largest and smallest values in a list without using max() or min(). 
list1 = [1,2,3,4,5,6,7,8,9,10]

def Largest_and_smallest(list1):
    largest = list1[0]
    smallest = list1[0]
    for num in list1:
        if num > largest:
            largest = num
        if num < smallest:
            smallest = num
    return (largest, smallest)

#print(Largest_and_smallest(list))

max,min = Largest_and_smallest(list1) #Unpacking Tuple
print(min,max)

#3. Lists — Remove all duplicate values from a list while preserving the original order. 


    
