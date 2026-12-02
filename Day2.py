'''1.write a python program to get a users name as input and print a welcome message'''

# name = ("Dhinesh karthik ")
# print("welcome", name)

'''2.write a python program to get two numbers as input and display their sum'''

# num1 = int(input("Enter first number:"))
# num2 = int(input("Enter second number:"))
# print("Addtion:",num1 + num2)
# print("Subtraction:",num1 - num2)
# print("Multiplication:",num1 * num2)
# print("Division:",num1 / num2)

'''3.write a python program to get student name, age, and college name and display the details'''

# name = input("Enter student name:")
# age = int(input("Enter student age:"))
# college = input("Enter college name:")
# print("\n")
# print("====STUDENT DETAILS====")
# print("Name:",name)
# print("Age:",age)
# print("College:",college)

'''4.write a python program to get two numbers and display thier addition, subtraction, multiplication and division'''

# a = int(input("Enter first number:"))
# b = int(input("Enter second number:"))
# print("Addtion:",a + b)
# print("Subtraction:",a - b)
# print("Multiplication:",a * b)
# print("Division:",a / b)

'''5.write a python program to get a rectangle's length and width and display its area'''

# length = float(input("Enter the length of the rectangle:"))
# width = float(input("Enter the width of the rectangle:"))
# area = length * width
# print("Area of the rectangle:", area)

'''6.write a python program to get a number as input and display its square and cude'''

# num = int(input("Enter a number:"))
# square = num **2
# cube = num **3
# print("Square of the number:", square)
# print("Cube of the number:",cube)

'''7.write a python program to get a student's marks in five subjects and display the total and average'''

# regno = input("Enter student regno:")
# name = input("Enter student name:")
# department = input("Enter student department:")
# m1 = int(input("Enter marks for subject 1:"))
# m2 = int(input("Enter marks for subject 2:"))
# m3 = int(input("Enter marks for subject 3:"))
# m4 = int(input("Enter marks for subject 4:"))
# m5 = int(input("Enter marks for subject 5:"))

# total = m1 + m2 + m3 + m4 + m5
# average = total / 5

# print("\n===STUDENT MARKS DETAILS===")
# print("Total marks:", total)
# print("Average marks:", average)

'''8.write a python program to get the radius of a circle and display its area'''

# radius = float(input("Enter the radius of the circle:"))
# area = 3.14 * radius **2
# print("Area of the circle:", area)

'''9.write a python program to get an employee's name, ID, and salary and display the details'''

# emp_id = input("Enter employee ID:")
# emp_name = input("Enter employee name:")
# emp_salary = float(input("Enter employee salary:"))

# print("\n===EMPLOYEE DETAILS===")
# print("Employee ID:", emp_id)
# print("Employee Name:", emp_name)
# print("Employee Salary:", emp_salary)

'''10.write a python program to get temparature in celsius and display the equivalent temparature in fahrenheit'''

# celsius = float(input("Enter temperature in Celsius:"))
# fahrenheit = (celsius * 9/5) + 32
# print("Temperature in Fahrenheit:", fahrenheit)

'''DAY 2 test'''

'''1.student vote eligibility'''

# age = int(input("Enter student age:"))
# if age >= 18:
#      print("Student is eligible to vote.")
# else:
#      print("Student is not eligible to vote.")

'''2.to get two numbers and perform addition, subtraction, mutiplication, division, floor division, modulus and power operations '''

# a = int(input("Enter first number:"))
# b = int(input("Enter second number:"))

# print("\n")
# print("Addition:", a + b)   
# print("Subtraction:", a - b)
# print("Multiplication:", a * b)
# print("Division:", a / b)
# print("Floor Division:", a // b)
# print("Modulus:", a % b)
# print("Power:", a ** b)

'''3. to get three numbers and find the greatest number. Also check whether all three numbers are equal'''

# a = int(input("Enter first number:"))
# b = int(input("Enter second number:"))
# c = int(input("Enter third number:"))

# if (a > b and a > c):
#     print("Greatest number is:", a)
# elif (b > a and b > c):
#     print("Greatest number is:", b)
# else:
#     print("Greatest number is:", c)

# if (a == b == c):
#     print("All three numbers are equal.")
# else:
#     print("All three numbers are not equal.")   

'''4.to check whether a customer is eligible for a discount. conditions: age must be greater than or equal to 60, OR electricity consumption must be less than 100 units'''

# age = int(input("Enter customer age:"))
# consumption = float(input("Enter electricity consumption in units:"))

# if (age >= 60 or consumption < 100):
#     print("Customer is eligible for a discount.")
# else:
#     print("Customer is not eligible for a discount.") 

'''5.to identify whether a number is even or odd using the modulus operator and display the Boolean result'''

# num = int(input("Enter a number:"))
# is_even = num % 2 == 0
# is_odd = num % 2 != 0
# print("EVEN:", is_even)
# print("ODD:", is_odd)

'''6.to get two decimal numbers, covert them into binary and perform bitwise operations'''

# a = float(input("Enter first decimal number:"))
# b = float(input("Enter second decimal number:"))

# # Convert to integers for bitwise operations
# a_int = int(a)
# b_int = int(b)

# print("\n")
# print("Binary of", a, "is:", bin(a_int))
# print("Binary of", b, "is:", bin(b_int))

# print("\n")
# print("Bitwise AND:", a_int & b_int)
# print("Bitwise OR:", a_int | b_int)
# print("Bitwise XOR:", a_int ^ b_int)

'''7.to get a decimal number and convert it into binary, octal and hexadecimal formats'''

# num = int(input("Enter a decimal number:"))

# print("Binary", num, ":", bin(num))
# print("Octal", num, ":", oct(num))
# print("Hexadecimal", num, ":", hex(num))

'''8.to check whether a password satifies these conditions, conditions: minimum 8 characters, contains at least one digit, contains at one special character from @#$'''

# password = input("Enter a password:")

# if len(password) >= 8:
#     has_digit = any(char.isdigit() for char in password)
#     has_special = any(char in '@#$' for char in password)

#     if has_digit and has_special:
#         print("Password is valid.")
#     else:
#         print("Password must contain at least one digit and one special character from @#$")    

'''9.to create two variables containing the same list values and check  whether the variables have equal equal values and whether they refer to the same object.'''

# a = [10, 20, 30]
# b = [10, 20, 30]
# c = a       

# print("a == b:", a == b)  # Check for equal values
# print("a is b:", a is b)  # Check for same object reference
# print("a is c:", a is c)  # Check for same object reference

# print(id(a))
# print(id(b))
# print(id(c))  

'''10.to evaluate the following expresions and display their results.'''

# a =10
# b = 5
# c = 2

# print("a + b * c =", a + b * c)
# print("(a + b) * c =", (a + b) * c) 
# print("a**b // c =", a**b // c)
# print("a>b and b>c =", a>b and b>c)
# print("a<b or b<c =", a<b or b<c)
# print("not(a==b) =", not(a==b))

'''11.to check whether a given number is a palindrome number without converting it into a string.'''

# num = int(input("Enter a number:"))
# original_num = num
# reversed_num = 0

# while num > 0:
#     digit = num % 10
#     reversed_num = reversed_num * 10 + digit
#     num = num // 10

# if original_num == reversed_num:
#     print(original_num, "is a palindrome.")
# else:
#     print(original_num, "is not a palindrome.") 

'''12.to check whether a number is an Automorphic number.'''

# num = int(input("Enter a number:"))
# square = num * num
# str_num = str(num)
# str_square = str(square)

# if str_square.endswith(str_num):
#     print(num, "is an Automorphic number.")
# else:
#     print(num, "is not an Automorphic number.")
