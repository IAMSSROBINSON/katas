def grade_report(score):
    
    match score:
        case n if n >= 90:
            return "A"
        case n if n >= 80 and n <= 89:
            return "B"
        case n if n >= 70 and n <= 79:
            return "C"
        case n if n >= 60 and n <= 69:
            return "D"
        case _:
            return "F"
    
    
print(grade_report(95)) # A
print(grade_report(82)) # B
print(grade_report(59)) # F
    