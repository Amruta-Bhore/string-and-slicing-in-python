#  1.
#Strings in python are surrounded by either single quotation marks, or double quotation marks.
#'hello' is the same as "hello".
#You can display a string literal with the print() function:

print("Hello")
print('Hello')

#  2.
#Quotes Inside Quotes
#1.You can use quotes inside a string, as long as they don't match the quotes surrounding the string:

print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')

#  3.
#Multiline Strings

#You can assign a multiline string to a variable by using three quotes:

a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(a)

#  4.
#Strings are Arrays

#Like many other popular programming languages, strings in Python are arrays of unicode characters.
#However, Python does not have a character data type, a single character is simply a string with a length of 1.
#Square brackets can be used to access elements of the string.

a = "Hello, World!"
print(a[1])


#  5.
#Looping Through a String

#strings are arrays, we can loop through the characters in a string, with a for loop.

for x in "banana":
  print(x)
  

#  6.
#String Length

#To get the length of a string, use the len() function.

a = "Hello, World!"
print(len(a))


#  7.
#Check String

#1.To check if a certain phrase or character is present in a string, we can use the keyword in.

#Check if "free" is present in the following text:

txt = "The best things in life are free!"
print("free" in txt)

#Use it in an if statement:

#Print only if "free" is present:
txt = "The best things in life are free!"
if "free" in txt:
  print("Yes, 'free' is present.")
  

#  8.
#Check if NOT

#To check if a certain phrase or character is NOT present in a string, we can use the keyword not in.

#Check if "expensive" is NOT present in the following text:

txt = "The best things in life are free!"
print("expensive" not in txt)

#Use it in an if statement:

#print only if "expensive" is NOT present:

txt = "The best things in life are free!"
if "expensive" not in txt:
  print("No, 'expensive' is NOT present.")