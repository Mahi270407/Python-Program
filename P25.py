#(25) Return Multiple Values from Function 

def student_details(): 
    name = "Yash" 
age = 21 
course = "BCA" 
    name, age, course 

# Receiving multiple values 

n, a, c = student_details() 
print("Name:", n) 
print("Age:", a) 
print("Course:", c)