#(13) Frequency of Characters 


text = "banana" 
freq = {} 
for char in text: 
    freq[char] = freq.get(char, 0) + 1 
    print(freq) 

#{'b': 1}
#{'b': 1, 'a': 1}
#{'b': 1, 'a': 1, 'n': 1}
#{'b': 1, 'a': 2, 'n': 1}
#{'b': 1, 'a': 2, 'n': 2}
#{'b': 1, 'a': 3, 'n': 2}    