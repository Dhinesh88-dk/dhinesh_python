'''1.write a python to check whether a number is positive and even using logical AND (and).'''

# num = int(input("Enter a number: "))

# if num > 0 and num % 2 == 0:
#     print("The number is positive and even.")
# else:
#     print("The number is not positive and even.") 

'''2.write a python program to check whether a peprson is eligible to vote (age greater than or equal to 18).'''

# age = int(input("Enter your age: "))

# if age >= 18:
#     print("You are eligible to vote.")      

# else:
#     print("You are not eligible to vote.")

'''3.write a python program to whether a number is divisible by both 3 and 5.'''

# n = int(input("Enter a number: "))

# if n % 3  and n % 5 :
#     print("The number is divisible by both 3 and 5.")

# elif n / 3 :
#     print("Divisible by 3")

# elif n / 5 :
#     print("Divisible by 5")

# else:
#     print("Both are not divisible")
    
'''4.write a python program to check whether a number is between 10 and 50'''

# num = int(input("Enter a number:"))

# if (num>=10 and num <=50):
#     print("The number is found between 10 and 50")
# else:
#     print("The number not found between 10 and 50")

'''5.write a python program to check whether a student passes both Mathematics and Science(marks greater than or equal to 35).'''

# n = int(input("Enter Mathematics marks:"))
# m = int(input("Enter Science marks:"))

# if (n >= 35 and m >= 35):
#     print("The student has passed both Mathematics and Science.")
# else:
#     print("The student has not passed both Mathematics and Science.")   

'''6.write a python program to check whether a number is divisible by either 2 or 7 using logical OR (or).'''

# num = int(input("Enter a number: "))

# if num % 2  or num % 7 :
#     print("The number is divisible by either 2 or 7.")
# else:
#     print("The number is not divisible by either 2 or 7.")

'''7.write a python program to check whether a person is eligible for a driving license (age greater than or equal to 18 and has passed the license test).'''

# age = int(input("Enter your age: "))
# license_passed = input("Have you passed the license test? (yes/no): ")

# if age >= 18 and license_passed == "yes":
#     print("You are eligible for a driving license.")
# else:
#     print("You are not eligible for a driving license.")

'''8.to check whether a given character is a vowel or not.'''

# char = input("Enter a character: ")

# if char in "aeiouAEIOU":
#     print("The character is a vowel.")
# else:
#     print("The character is not a vowel.")


##============================DAY 3 WORKBOOK============================##

'''1.Check whether a numer is positive, negative, or zero using if-elif-else.'''

# num = int(input("Enter a number: "))

# if num > 0:
#     print("The number is positive.")
# elif num < 0:
#     print("The number is negative.")
# else:
#     print("The number is zero.")

'''2.Get two numbers and find the greatest using if-else, sample: input:12,20 output:20 is the greatest number, input should get single line input'''

# a, b = map(int, input("Enter two numbers : ").split())

# if a > b:
#     print(f"{a} is the greatest number.")   
# else:
#     print(f"{b} is the greatest number.")

'''3.get a students mark and display the grade: 90-100: A, 80-89: B, 70-79: C, 50-59: D, below 50: F'''

# m = int(input("Enter the student's mark: "))

# if m >= 90:
#     print("The student's grade is A.")
# elif m >= 80:
#     print("The student's grade is B.")
# elif m >= 70:
#     print("The student's grade is C.")
# elif m >= 50:
#     print("The student's grade is D.")
# else:
#     print("The student's grade is F.")

'''4.find the greatest among three numbers using nested if-else, sample input:12 45 30 output: 45 is the greatest number.'''

# a, b, c = map(int, input("Enter three numbers: ").split())

# if a > b:
#     if a > c:
#         print(f"{a} is the greatest number.")
#     else:
#         print(f"{c} is the greatest number.")
# else:
#     if b > c:
#         print(f"{b} is the greatest number.")
#     else:
#         print(f"{c} is the greatest number.")

'''5.ca;culate the electricity bill based on the following conditions: 0-100 units : Rs. 2/unit, 101-200 units: Rs. 3/unit, above 200 units: Rs. 5/unit.'''

# units = int(input("Enter the number of units consumed: "))

# if units <= 100:
#     bill = units * 2
# elif units <= 200:
#     bill = 100 * 2 + (units - 100) * 3
# else:
#     bill = 100 * 2 + 100 * 3 + (units - 200) * 5

# print(f"The electricity bill is Rs. {bill}.")

'''6.simulate an ATM withdrawal using nested if-else, conditions: correct PIN:1234, Amount must be positive, sufficient balance must be available, amount must be a multiple of 100.'''

# balance = 5000
# pin = int(input("Enter your PIN: "))

# if pin == 1234:
#     amt = int(input("Enter amount:"))
#     if amt<=balance:
#         print("Withdrawal successful.")
#         print("Balance:", balance-amt)

#     else:
#         print("Insufficient balance.")
# else:
#     print("Incorrect PIN")

'''7.Determine whether it is a leap year.'''

# year = int(input("Enter a year: "))

# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print(f"{year} is a leap year.")
# else:
#     print(f"{year} is not a leap year.")   

'''8.given three angles, check whether they form a valid triangle. All angles must br greater than zero, sum must equal 180.'''

# a=60
# b=60
# c=60
# sum = a+b+c 

# if sum==180 :
#     print("Valid Triangle")
# else:
#     print("Not valid triangle")

'''9.calculate the final price based on purchase amount, above rs.10000:20% discount, above rs.5000:10% discoount, otherwise: no discount'''

# amt = float(input("Enter purchase amount: "))

# if amt > 10000:
#     discount = amt * 0.20
# elif amt > 5000:
#     discount = amt * 0.10
# else:
#     discount = 0

# final_price = amt - discount

# print("Discount:", discount)
# print("Final price:", final_price)

'''10.get cost price and selling price and determine profit, loss, or no profit/no loss.sample input:CP500, SP650 output:profit of 150'''

# cp = int(input("Enter cost price: "))
# sp = int(input("Enter selling price: "))

# if sp > cp:
#     print("Profit of", sp - cp)
# elif cp > sp:
#     print("Loss of", cp - sp)
# else:
#     print("No profit, no loss")

'''11.find the second-largest number among three integers without using sort() or max(),sample 15 42 27 output: SEcond largest=27.'''

# a, b, c = map(int, input("Enter three numbers: ").split())

# if (a >= b and a <= c) or (a >= c and a <= b):
#     print("Second largest =", a)
# elif (b >= a and b <= c) or (b >= c and b <= a):
#     print("Second largest =", b)
# else:
#     print("Second largest =", c)

'''12.check whether a given date is valid. validate month, validate number of days, cansider leap years.'''

# d, m, y = map(int, input("Enter day month year: ").split())

# if m == 2:
#     if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
#         days = 29
#     else:
#         days = 28
# elif m in (4, 6, 9, 11):
#     days = 30
# else:
#     days = 31

# if y > 0 and 1 <= m <= 12 and 1 <= d <= days:
#     print("Valid date")
# else:
#     print("Invalid date") 

'''13.calculate BMI from weight (kg) and height(m) and display the category.
        -below 18.5: underweight,18.5-24.9: normal, 25-29.9: overweight, 30 and above: Obese'''

# w = float(input("Enter weight in kg: "))
# h = float(input("Enter height in metres: "))

# bmi = w / (h ** 2)

# print("BMI:", round(bmi, 2))

# if bmi < 18.5:
#     print("Underweight")
# elif bmi < 25:
#     print("Normal")
# elif bmi < 30:
#     print("Overweight")
# else:
#     print("Obese")

'''14.check whether a number is: divisible by both 3 and 5, divisible only by 3, divisible only by5, not divisible by either.'''

# n = int(input("Enter a number: "))

# if n % 3 ==0 and n % 5==0 :
#     print("The number is divisible by both 3 and 5.")

# elif n % 3==0 :
#     print("Divisible by 3")

# elif n % 5==0 :
#     print("Divisible by 5")

# else:
#     print("Both are not divisible")

'''15.calculate railway ticket fare based on age and class.'''
'''age= below 5: free, 5-12:50% discount, 13-59: full fare, 60 and above:30% discount'''
'''class(base fare)= sleeper: rs.200, AC: rs.500, First class: rs.1000'''







'''===============================STUDENT MANAGEMENT SYSTEM==================================='''

'''regno, name, department, college, email, mobile, 5subjects(10th), total marks, average, grade system
   gradeA:bio/math, gradeB:cs/math, gradeC:cs/com, gradeD:CA/history'''
   



    