'''1.write a python program ot get a number and calculate the sum of its digits using while loop.'''

# num = int(input("Enter a number:  "))
# y=0
# total=0
# while num > 0:
#     y = num % 10
#     total = total + y
#     num = num // 10
# print(total)

'''2.write a python program to reverse a given number using a while loop without using string conversion.'''

# num = int(input("Enter a number:  "))
# y=0
# total=0
# while num > 0:
#     y = num % 10
#     total = total * 10 + y
#     num = num // 10
# print(total)

'''3.write a python to check whether a given number is a palindrome using a loop.'''

# num = int(input("Enter a number:  "))
# y=0
# total=0
# d = num
# while num > 0:
#     y = num % 10
#     total = total * 10 + y
#     num = num // 10
# print(total)

# if d==total:
#     print("Palindrome")
# else:
#     print("Not a Palindrome")

'''4.write a python program to count the number of even and odd digits in a given number'''

# n = int(input("Enter a number:  "))

# even = 0
# odd = 0

# while n > 0:
#     digit = n % 10
#     if digit % 2:
#         even =even+ 1
#     else:
#         odd = odd+1
#     n= n//10
# print("Even:",even)
# print("Odd:",odd)

'''5. To check whether a given number is prime using a for loop.'''

# num = int(input("Enter a number: "))

# if num <= 1:
#     print("Not a prime number")
# else:
#     for i in range(2, num):
#         if num % i == 0:
#             print("Not a prime number")
#             break
#     else:
#         print("Prime number")

'''6.to get a number and print its multiplication table 1 to 10 using a for loop.'''

# n = int(input("Enter a number: "))

# for i in range(1, 11):
#     print(n, "x", i, "=", n*i) 

'''7.to get two numbers and find their GCD using a loop.'''

# Python program to find GCD of two numbers using a loop

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# gcd = min(a, b)

# while gcd > 0:
#     if a % gcd == 0 and b % gcd == 0:
#         print("GCD =", gcd)
#         break
#     gcd -= 1

'''8.to print the following right-angled triangle pattern using nested loops.'''

# Right-angled triangle pattern

# rows = 5

# for i in range(1, rows + 1):
#     for j in range(i):
#         print("*", end=" ")
#     print()

'''9.to find and display duplicate elements in a list using loops.'''


# lst = [10, 20, 30, 20, 40, 10, 50]

# print("Duplicate elements are: ")

# for i in range(len(lst)):
#     for j in range(i + 1, len(lst)):
#         if lst[i] == lst[j]:
#             print(lst[i])

'''10.python program that stores a secret number and allows the user to guess it repeatedly using a while loop'''
'''conditions: 1.if the guess is greater than the secret number, display"Too HIgh", 2.if smaller display Too low, 3.if correct display "Correct guess"
stop the loop when the correct number is entered.'''         


# secret_number = 25

# guess = int(input("Guess the secret number: "))

# while guess != secret_number:
#     if guess > secret_number:
#         print("Too High")
#     else:
#         print("Too Low")

#     guess = int(input("Guess again: "))

# print("Correct Guess")

#(OR)

# g=23
# an=0
# while g !=an:
#     n=int(input("ent"))
#     if n==g:
#         print("Found ")
#         an+=g
#     else:
#          print("try again")

