'''1.get a word from the user and display it.'''
# n=input("Word: ")
# print(n)

'''2.get a string display the total number of characters using len().'''
# n=input("String: ")
# print(len(n))

'''3.get a string and display its first and last characters.'''
# n=input("String: ")
# print("1st char: ",n[0])
# print("2nd char: ",n[-1])

'''4.get a string and a position. Display the character at that index.'''
# n = input("Enter a string: ")
# pos = int(input("Enter the position: "))

# if 0 <= pos < len(n):
#     print("Character at index", pos, "is", n[pos])
# else:
#     print("Invalid position")

'''5.get a sentence and display it in uppercase.'''
# s = input("Enter a sentence: ")
# print(s.upper())

'''6.get a sentence and display it in lowercase.'''
# s=input("Enter a sentence: ")
# print(s.lower())

'''7.get a sentence and convert the first letter of every word to uppercase.'''
# s=input("Enter a number: ")
# print(s.title())

'''8.get a string and change uppercase letters to lowercase and lowercase letters to uppercase.'''
# s=input("String: ")
# print(s.swapcase())

'''9.get a string and a character. count how many times the character occurs.'''
# s=input("String: ")
# ch=input("Character: ")
# print(s.count(ch))

'''10.get a string and a character. check whether the character is present in the string.'''
# s=input("string: ")
# ch=input("Character: ")
# print(ch in s)

'''11.get a string containing spaces at the begining and end. remove those spaces.'''
# s=input("String: ")
# print(s.strip())

'''12.get a sentence and replace a given word with another word.'''
# s=input("Sentence: ")
# print(s.replace("python", "c"))

'''13.get a sentence and count the total number of words.'''
# s=input("Sentence: ")  

# words = s.split()

# count = len(words)

# print(count) 

'''14.get two strings and join them with a space between them.'''
# a=input("String1: ")
# b=input("String2: ")
# print(a+" "+b)

'''15.get a word and a number. Display the word repeated that many times.'''
# word=input("Enter: ")
# print(  word * 3)

'''16.get a sentence and a word. Check whether the senctence starts with that word.'''
# s=input("Sentence: ")
# w=input("Word: ")
# print(s.startswith(w))

'''17.endswith.'''
# s=input("Sentence: ")
# w=input("Word: ")
# print(s.endswith(w))

'''18.get a sentence and a word. Display the position where the word first occurs.'''
# a=input()
# b=input()
# print(a.index(b))

'''19.get a sentence and remove all spaces from it.'''
# s=input("Sentence: ")
# sp=s.replace(" ","")
# print(sp) 

'''20.get a string and display it in reverse order using string slicing.'''
# s=input("String: ")
# print(s[::-1])

'''21.get a string and check whether it is a palindrome. ignore letter case.'''
# string = input("Enter a string: ")

# s = string.lower()

# if s == s[::-1]:
#     print("Palindrome")
# else:
#     print("Not a palindrome")

'''22.get a string and count the number of vowels and consonants. ignore spaces, digits and symbols.'''
# s=input("String: ")
# v_c=0
# c_c=0

# for chr in s.lower():
#     if chr.isalpha():
#         if chr in ['a','e','i','o','u']:
#             v_c+=1
#         else:
#             c_c+=1
# print(v_c)
# print(c_c) 

'''23.get a string and a character. cpunt the frequency of that character without using count()'''

# n=input()
# c=input()
# count=0
# for chr in n.lower():
#     if chr==c:
#         count+=1
# print(count) 

'''24.get a string and create a new string containing each character only once, preserving its first occurance.'''
# n=input()
# b=""
# for chr in n.lower():
#     if chr not in b:
#         b+=chr
# print(b)

'''25.find and display the first charater that appears only once in the given string.'''
# n=input("Enter: ")
# b=""
# for chr in n:
#     if n.count(chr)==1:
#         b+=chr
# print(b[0]) 

'''26.get two words and check whether they are anagrams. Ignore uppercase and lowercase diffrences.'''
