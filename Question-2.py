# Dictionary Operations in Python: Merging Two Dictionaries
dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}

def merge():
    merged_dict = {**dict1, **dict2}
    return merged_dict

result = merge()
print("Merged dictionary:", result)
