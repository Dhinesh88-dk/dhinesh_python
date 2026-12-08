'''1.calculate the sum of all elements in a list without using sum()'''
# list=[10,20,30,40,50]
# total=0
# for i in list:
#     total+=i
# print(total) 

'''2.find the largest number in a list without using max().'''
# numbers = [12, 45, 7, 89, 23, 56]

# largest = numbers[0]

# for num in numbers:
#     if num > largest:
#         largest = num

# print("Largest number:", largest)

'''3.find the smallest number in a list without using min()'''
# numbers = [12, 45, 7, 89, 23, 56]

# smallest = numbers[0]

# for num in numbers:
#     if num < smallest:
#         smallest = num

# print("Smallest number:", smallest)

'''4.count the total number of even and odd elements in a list.'''
# lst = [10, 7, 4, 9, 12]

# even = 0
# odd = 0

# for i in lst:
#     if i % 2 == 0:
#         even += 1
#     else:
#         odd += 1

# print("Even elements:", even)
# print("Odd elements:", odd)

'''5.count positive numbers, negative numbers, and zeros in a list.'''
# lst = [10, -5, 0, 7, -2, 0, 15]

# positive = 0
# negative = 0
# zero = 0

# for i in lst:
#     if i > 0:
#         positive += 1
#     elif i < 0:
#         negative += 1
#     else:
#         zero += 1

# print("Positive numbers:", positive)
# print("Negative numbers:", negative)
# print("Zeros:", zero)

'''6.find the average of all elements in a list without using sum()'''
# lst = [10, 20, 30, 40, 50]

# total = 0

# for i in lst:
#     total += i

# average = total / len(lst)

# print("Average =", average) 

'''7.get a number from the user and check whether it existsin the list.'''
# lst = [10, 20, 30, 40, 50]

# num = int(input("Enter a number: "))

# if num in lst:
#     print("Number exists in the list")
# else:
#     print("Number does not exist in the list")
    
'''8.count how many times a given number appears in a list.'''
# lst = [10, 20, 30, 20, 40, 20, 50]

# num = int(input("Enter a number: "))

# count = 0

# for i in lst:
#     if i == num:
#         count += 1

# print("The number appears", count, "times")

'''9.print all elements present at even positions.'''
# lst = [10, 20, 30, 40, 50, 60]

# print("Elements at even positions:")

# for i in range(1, len(lst), 2):
#     print(lst[i]) 

'''10.reverse the elements of a list without using reverse() or slicing.'''
# lst = [10, 20, 30, 40, 50]

# rev = []

# for i in range(len(lst) -1, -1, -1):
#     rev.append(lst[i])

# print(rev)  

'''11.find the second-largest element in a list without using sort() or max()'''
lst = [10, 50, 30, 40, 20]

largest = second_largest = float('-inf')

for i in lst:
    if i < largest:
        second_largest = largest
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i

print("Second largest element:", second_largest)   