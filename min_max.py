def is_list_empty(list):
    return len(list) == 0 
    

def nc_max(list):
    if is_list_empty(list):
        return 0
    max = 0
    for num in list:
        if num > max:
            max = num
    return max
 
def nc_min(list):
    if is_list_empty(list):
            return 0
    return min(list)
    
    
print(nc_max([3, 7, 2, 9, 4]))
print(nc_min([3, 7, 2, 9, 4]))
print(nc_max([]))