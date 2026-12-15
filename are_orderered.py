def are_ordered(list):
    if len(list) == 0:
        return False
    
    count = 0
    current_number = 0
    for num in list:
        if num > current_number:
            current_number = num
            count += 1
    return count == len(list)

print(are_ordered([1, 2, 5, 8])) # True
print(are_ordered([1, 5, 2, 8])) # False
print(are_ordered([])) # False