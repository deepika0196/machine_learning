student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}
student_grades = {}
# for i,j in student_scores.items():
#     if j>90:
#         student_grades[i]="Outstanding"
#     elif j>80 and j<=90:
#         student_grades[i]="Exceeds Expectations"
#     elif j>70 and j<=80:
#         student_grades[i]="Acceptable"
#     else:
#         student_grades[i]="Fail" 

for student in student_scores:
    score = student_scores[student]
    if score > 90:
        student_grades[student] = "Outstanding"
    elif score > 80:
        student_grades[student] = "Exceeds Expectations"
    elif score > 70:
        student_grades[student] = "Acceptable"
    else:
        student_grades[student] = "Fail"
        
        
print(student_grades)