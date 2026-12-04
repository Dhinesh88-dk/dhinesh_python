'''2.to print a inverted right-angled triangle.'''

# rows = 5

# for i in range(rows, 0, -1):
#     print("*" * i)

#(OR)

# rows = 5

# for i in range(rows, 0, -1):
#     for j in range(i):
#         print("*", end="  ")
#     print()

'''3.to print square pattern.'''

# rows = 5

# for i in range(rows):
#     for j in range(rows):
#         print("*", end=" ")
#     print()    
    
'''4.to print Hollow Square Pattern.'''

# n = 5  

# for i in range(n):
#     for j in range(n):
#         if i == 0 or i == n - 1 or j == 0 or j == n - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

'''5.to print Pyramid Pattern.'''

# n = 5

# for i in range(1, n + 1):
#     print(" " * (n - i), end=" ")
#     print("* " * i) 

'''6.to print inverted pyramid pattern.'''

rows = 5

for i in range(rows, 0, -1):
    print(" " * (rows - i) + "* " * i) 