#anagram checker
str1 = input("enter a string : ")
str2 = input("enter another string : ")
a = ''.join(sorted(str1))
b = ''.join(sorted(str2))
if a==b:
	print('the given strings are anagrams . ')
else:
	print("the given strings are not anagrams . ")

