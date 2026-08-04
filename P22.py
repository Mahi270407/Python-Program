#(22) Set Functions/Methods Example 

s = {10, 20, 30} 
print("Original set:", s) 
s.add(40) 
print("After add(40):", s) 
s.update([50, 60]) 
print("After update([50, 60]):", s) 
s2 = s.copy() 
print("Copied set:", s2) 
s.pop() 
print("After pop():", s) 
s.discard(20) 
print("After discard(20):", s) 
s.remove(30) 
print("After remove(30):", s) 
s.clear() 
print("After clear():", s) 
# Set operations 
a = {1, 2, 3} 
b = {3, 4, 5} 
print("Set A:", a) 
print("Set B:", b) 
print("Union:", a.union(b)) 
print("Intersection:", a.intersection(b)) 
print("Difference:", a.difference(b)) 

#Original set: {10, 20, 30}
#After add(40): {40, 10, 20, 30}
#After update([50, 60]): {40, 10, 50, 20, 60, 30}
#Copied set: {50, 20, 40, 10, 60, 30}
#After pop(): {10, 50, 20, 60, 30}
#After discard(20): {10, 50, 60, 30}
#After remove(30): {10, 50, 60}
#After clear(): set()
#Set A: {1, 2, 3}
#Set B: {3, 4, 5}
#Union: {1, 2, 3, 4, 5}
#Intersection: {3}
#Difference: {1, 2}