print("Hello World.")
print("Hello", 5) 
print(123*4)
# Printing a string with double quotes
print("Do you know about \"kingsguard\"")

# Data types in Python
a = 1 #integer
b = 1.5 #float
c = "Hello" #string
print(a,b,c)
print("Type of a is: ",type(a))

dict1 = {"name": "Tree", "age":2, "color":"green"}
print(dict1)

f="1"
e="2"
print(f+e) #concatenation of strings

#typecaasting

x= "1"
y="2"
print(int(x)+int(y)) #typecasting string to integer

#input from user
# name = input("Enter your name: ")
# print("Hello", name)

#concatination of strings
# a= input("Enter number 1: ")
# b=input("Enter number 2: ")
# print(a+b)

#To perfrom addition of two numbers we need to typecast the input values to integer
# a= input("Enter number 1: ")
# b=input("Enter number 2: ")
# print(int(a)+int(b))

# To perform subtraction of two numbers we need to typecast the input values to integer
# a= input("Enter number 1: ")
# b=input("Enter number 2: ")
# print(int(a)-int(b))


#Strings in Python
name = "Kingsguard"
print(name)
print(name[0]) #printing first character of string
print(name[1]) #printing second character of string
print(name[2]) #printing third character of string
print(name[3]) #printing fourth character of string
#If we don't know the length of string we can use for loop to print each character of string in new line
for character in name:
    print(character ) #printing each character of string in new line    

names = "Hasnat,hasnain"
print(names[0:6]) #prints from zero index to 5th index (n-1) that is why we use 6 to print till 5th index
print(len(names)) #prints length of string

fruit = "banana"
fruitLen = len(fruit)
print(fruitLen) #prints length of fruit string
print(fruit[:6]) #prints from 0 index to 5th index zero will automatiacally be taken if we don't specify it.
print(fruit[2:]) #prints from 2nd index to end of string
print(fruit[-1]) #prints last character of string
print(fruit[-3]) #prints third last character of string

#Methods in Python

name = "sultan"
print(name[-3:-1])
print(len(name)) #prints length of string
print(name.upper()) #converts string to uppercase
print(name.lower()) #converts string to lowercase

character = "!!!sultan!!!!!"
print(character.rstrip("!")) #removes the trailing characters from string but not the leading characters

#replace method replaces the old string with new string
name = "sultan"
print(name.replace("sultan","kingsguard")) #replaces sultan with kingsguard

#split method splits the string into list of strings based on the separator provided
string = "this is a string"
print(string.split(" ")) #splits the string into list of strings based on space separator
print(string.capitalize()) #capitalizes the first character of string
print(string.split("i")) #splits the string into list of strings based on "i" separator
print(string.split("s")) #splits the string into list of strings based on "s" separator

# Center method centers the string based on the width provided
string = "this is a string"
print(string.center(50)) #centers the string in a field of width 50
print(len(string.center(50))) #prints the length of centered string
#Count method counts the number of occurrences of a substring in a string
string = "this is a string"
print(string.count("s")) #counts the number of occurrences of "s" in the string

#Endswith method checks if the string ends with the specified suffix
string = "this is a string"
print(string.endswith("g")) #checks if the string ends with "g"