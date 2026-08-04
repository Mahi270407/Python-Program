#(24) Dictionary Functions/Methods Example 

d = {'name': 'Bob', 'age': 22, 'city': 'Rajkot'} 
print("Original dictionary:", d) 
print("Length:", len(d)) 
print("Get 'age':", d.get('age')) 
d.update({'gender': 'Male'}) 
print("After update:", d) 
d.pop('city') 
print("After pop('city'):", d) 
d['country'] = 'India' 
print("After adding key 'country':", d) 
print("Keys:", d.keys()) 
print("Values:", d.values()) 
print("Items:", d.items()) 
d2 = d.copy() 
print("Copied dictionary:", d2) 
d.clear() 
print("After clear:", d)

#Original dictionary: {'name': 'Bob', 'age': 22, 'city': 'Rajkot'}
#Length: 3
#Get 'age': 22
#After update: {'name': 'Bob', 'age': 22, 'city': 'Rajkot', 'gender': 'Male'}
#After pop('city'): {'name': 'Bob', 'age': 22, 'gender': 'Male'}
#After adding key 'country': {'name': 'Bob', 'age': 22, 'gender': 'Male', 'country': 'India'}
#Keys: dict_keys(['name', 'age', 'gender', 'country'])
#Values: dict_values(['Bob', 22, 'Male', 'India'])
#Items: dict_items([('name', 'Bob'), ('age', 22), ('gender', 'Male'), ('country', 'India')])
#Copied dictionary: {'name': 'Bob', 'age': 22, 'gender': 'Male', 'country': 'India'}
#After clear: {}