# from collections import defaultdict

# default_dict = defaultdict(list)
# default_dict['a'].append(1)
# default_dict['a'].append(2)
# default_dict['b'].append(3)
# print(default_dict) # Output: defaultdict(<class 'list'>, {'a': [1, 2], 'b': [3]})


# default_dict = defaultdict(int)
# default_dict['a'] += 1
# default_dict['b'] += 2
# print(default_dict) # Output: defaultdict(<class 'int'>, {'a': 1, 'b': 2})

def count_chars(s):
    count_dict = {}
    for char in s:
        count_dict[char] = count_dict.get(char, 0) + 1
    return count_dict

string = "hello world"
print(count_chars(string))