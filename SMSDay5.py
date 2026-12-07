'''1.product of digits'''
'''get a number and calculate the product of all its digits.'''

# n = int(input("Enter a number: "))
# digit=1
# total=1

# while n>0:
#     digit = n % 10
#     total = total * digit
#     n = n // 10
# print(total)

'''2.Find the smallest digit present in a given number.'''

# n = int(input("Enter a number: "))
# digit=1
# total=n

# while n>0:
#     digit = n % 10
#     if(digit<total):
#         total=digit
#         n = n // 10
# print("Smallest:",total)

'''3.get a number and a digit, then count how many times that digit occurs.'''

# n=int(input("Enter a number: "))
# a=int(input("Digit="))
# f=0
# temp=n
# while temp>0:
#     d=temp%10
#     if d==a:
#         f+=1
#     temp=temp//10
# print("Frequency=  ", f) 

'''4.get a number and remove all occurrences of a particular digit without converting the number into a string.'''

# n= int(input("Number: "))
# a= int(input("Digit: "))
# result=0
# p=1

# while n>0:
#     r=n%10
#     if r!=a:
#         result+= r*p
#         p*=10
#     n=  n // 10
# print(result) 

'''5.calculate the sum of the squares of all digits in a number.'''

# num = int(input("Enter a number: "))
# temp = 0

# while num > 0:
#     digit = num % 10
#     temp = temp + (digit * digit )
#     num = num // 10

# print(temp)

'''11.....'''

# n=int(input())
# temp=n
# sum=0
# while temp>0:
#     digit=temp%10
#     sum+=digit
#     temp=temp//10
# if n%sum==0:
#     print("harshad")
# else:
#     print("not ")

'''6.sum of the square of the cubes of all digits in a given number.'''

# n=input("Enter a number: ")
# b=list(n)
# sum=0
# for i in range(len(b)):
#     sum +=int(b[i])**3
# print(sum)

'''7.sum of digits at alternate positions in a number'''

# n=(input("12345"))
# total=0

# for i in range(0,len(n),2):
#     total=total+int(n[i])
# print(total)

'''8.find the second-largest distinct digit in a given number.''' 


