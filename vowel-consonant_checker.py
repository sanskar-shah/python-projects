vowels = ['a' , 'e' , 'i' , 'o' , 'u']
usr = input("enter a string : ")
if usr.isalpha():
  usr.lower()
  if usr in vowels:
    print("the given string is a vowels letter . ")
  else:
    print("the given string is a consonant letter . ")
else:
  print("please enter a string . ")