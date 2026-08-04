#(26) Local and Global Variables Example 

x = 10  # Global variable 
def show(): 
    x = 5  # Local variable 
print("Local x:", x) 
def display(): 
    global x 
x = x + 5 
print("Modified Global x:", x) 
show() 
display() 
print("Global x after function call:", x) 

#Local x: 10
#Modified Global x: 15
#Global x after function call: 15