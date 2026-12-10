'''1.create a list containing 10 numbers with duplicate values. convert the list into a set and display anly unique number.'''
# n=[10, 20, 30, 10, 40, 30]
# print(set(n))  

'''2.accept a string from the user and display all unique characters using a set.'''
# s=input()
# print(set(s)) 

'''3.create a set of 10 numbers. accept a number from the user, add it to the set and remove another specified number.'''
# n={1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
# print(n)
# a=int(input("Ent no. to add: "))
# b=int(input("Ent no. to remove: "))
# n.add(a)
# n.remove(b)
# print(n) 

'''4.create a dictionary containing five subject names and their marks. calculate and display the total and average maeks.'''
# dic={"DS":90,"C":95,"Python":97,"Java":88,"Maths":80}
# total=0
# avg=0
# vl=dic.values()
# for i in vl:
#     total+=i
# avg=total//len(dic.keys())
# print(total)
# print(avg) 

'''5.create a dictionary containing five employee names and their salaries. find the employee receiving the highest salary.'''
# emp={
#     "Stark":500000,
#     "Steve":400000,
#     "Shang_chi":500008,
#     "Cyclops":350000,
#     "Thor":950000
# }
# name=max(emp, key=emp.get)
# print("The Higgest salary: ",name)  

'''6.accept a sentence and count how many times each word appears using a dictionary.'''
# stm=input("Enter a Sentence: ")
# word=stm.split()
# d={}

# for i in word:
#     if i in d:
#         d[i]+=1
#     else:
#         d[i]=1
# print(d)  

'''7.create two sets containing numbers from the user. Display the common elements using intersection.'''
# a={10, 20, 30}
# b={30, 40, 50}
# c=a.intersection(b)
# print(c) 
#(OR)
# a=set(map(int, input().split()))
# b=set(map(int, input().split()))
# c=a.intersection(b)
# print(c) 

'''8.create a student dictionary and check whethera particular key exists. If it does not exist, display an appropriate message.'''
# std= {
#     "name":"dk",
#     "class":12,
#     "section":"B",
#     "marks":90     
# }
# key=input("Enter key to be sorted: ")
# if key in std:
#     print("The key is available")
# else:
#     print("Invalid key") 

'''9.create a set containing numbers from 1 to 30. Seperate even and odd numbers into two different sets.'''
# s=set(range(1,31))
# e=set()
# o=set()

# for i in s:
#     if i % 2 == 0:
#         e=e|{i}
#     else:
#         o=o|{i}
# print("Even: ",e)
# print("Odd: ",o) 
        
'''10.accept a string and count the frequency of each character using a dictionary.'''
# n=input("Enter: ")
# d={}
# for i in n:
#     if i in d:
#         d[i]+=1
#     else:
#         d[i]=1
# print(d)         