import re

def check_usernames(usernames):
    count = 0
    pattern = r"^[a-z0-9_]{5,20}$"
    for user in usernames:
        if re.search(pattern, user):
            count += 1
        
    return count == len(usernames)
    
    
    
print(check_usernames(['dave_92', 'sam1']))
print(check_usernames(['dave_92', 'samantha1']))
