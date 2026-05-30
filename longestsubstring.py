s = "dvdf"
characters_list = list(s)

if len(characters_list) == 1:
    print(1)

current_substring = []
largest = 0

for x in characters_list:
    while x in current_substring:
        current_substring.pop(0)
    current_substring.append(x)
    if len(current_substring) > largest:
        largest = len(current_substring)


print(largest)
