def sum_digits(number):
    total = 0
    string = str(number)
    
    for character in string:
        if character.isnumeric():
            convert_to_number = int(character)
            total += convert_to_number

    return total

print(sum_digits(10.5))