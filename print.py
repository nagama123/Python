Name = "Pritam"
age = 20
course_name = "Electrical Engineering"
course_fee = 80000
print(f"{Name} is {age} years old, enrolled in {course_name}, and the course fee is Rs. {course_fee}.")
print(type(Name))
print(type(age))
print(type(course_name))
print(type(course_fee))

a,b,c = 10,20,30
a,c = c,a
print(a,b,c)

notebooks = 7
price = 45
discount = 25
friends = 2
total = notebooks * price
discounted_bill = total - discount
each_share = discounted_bill / friends

print("Total Amount: Rs.", total)
print("Discounted Bill: Rs.", discounted_bill)
print("Each Friend Share: Rs.", each_share)