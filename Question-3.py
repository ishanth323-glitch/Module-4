# Dictionary: Sort a Dictionary by Keys and Values
dictionary = {
    'banana': 'yellow',
    'apple': 'red',
    'grape': 'purple',
    'cherry': 'crimson'
}

sorted_by_keys = dict(sorted(dictionary.items()))
sorted_by_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))

print("Original dictionary:", dictionary)
print("Sorted by keys:", sorted_by_keys)
print("Sorted by values:", sorted_by_values)
