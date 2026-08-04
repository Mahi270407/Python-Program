#(20) Python program demonstrating tuple functions/methods 

t = (5, 3, 8, 6, 3) 
print("Tuple:", t) 
print("Length:", len(t)) 
print("Count of 3:", t.count(3)) 
print("Index of 8:", t.index(8)) 
print("Sorted:", sorted(t)) 
print("Min:", min(t)) 
print("Max:", max(t)) 

# Python does not have cmp(), so we use comparison operators 

t2 = (5, 3, 8) 
print("Comparison with (5, 3, 8):", t == t2) 
print("Reversed:", tuple(reversed(t)))

#Tuple: (5, 3, 8, 6, 3)
#Length: 5
#Count of 3: 2
#Index of 8: 2
#Sorted: [3, 3, 5, 6, 8]
#Min: 3
#Max: 8
#Comparison with (5, 3, 8): False
#Reversed: (3, 6, 8, 3, 5)