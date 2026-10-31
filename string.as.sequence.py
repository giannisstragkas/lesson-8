string = 'Sample String'

print((string + ', ') * 3) # mult
print(string[1]) # indexing
print(string[1:4] + string[-4:-1]) # slicing
print(len(string))
print(max('sample'))
print(min('string'))
print(string.index('am'))
print(string.count("S"))
new_str = string[:1] + 'i' + string[2:]
print(new_str)