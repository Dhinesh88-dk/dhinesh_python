'''===============================STUDENT MANAGEMENT SYSTEM==================================='''

'''regno, name, department, college, email, mobile, 5subjects(10th), total marks, average, grade system
   gradeA:bio/math, gradeB:cs/math, gradeC:cs/com, gradeD:CA/history'''
   
        
print("===== STUDENT MANAGEMENT SYSTEM =====")

regno = (input("Enter register number: "))
name = input("Enter student name: ")
department = input("Enter department: ")
college = input("Enter college name: ")
email = input("Enter email: ")
mobile = int(input("Enter mobile number: "))

tamil = int(input("Enter Tamil mark: "))
english = int(input("Enter English mark: "))
maths = int(input("Enter Maths mark: "))
science = int(input("Enter Science mark: "))
social = int(input("Enter Social Science mark: "))

total = tamil + english + maths + science + social
average = total / 5

if average >= 90:
    grade = "A"
    group = "Bio / Maths"
elif average >= 75:
    grade = "B"
    group = "CS / Maths"
elif average >= 60:
    grade = "C"
    group = "CS / Commerce"
else:
    grade = "D"
    group = "CA / History"

print("\n===== STUDENT DETAILS =====")
print("Register Number:", regno)
print("Name:", name)
print("Department:", department)
print("College:", college)
print("Email:", email)
print("Mobile:", mobile)
print("Total Marks:", total, "/ 500")
print("Average:", average)
print("Grade:", grade)
print("Eligible Group:", group)
    
    