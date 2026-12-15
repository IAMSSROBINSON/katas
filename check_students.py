def check_students(list, cohort_string):
    student_cohort_list = 0
    for student in list:
        if student['cohort'] == cohort_string:
            student_cohort_list += 1 
    return student_cohort_list == len(list) 

print (check_students([
    {"name": "Ben", "cohort": "October"},
    {"name": "Amanda", "cohort": "April"},
    {"name": "Matt", "cohort": "April"}
  ], "April"))