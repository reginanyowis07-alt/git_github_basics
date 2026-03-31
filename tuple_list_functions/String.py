# String is a sequnce of characters enclosed in quotes: text, letters, nummber, symbols
# They are immutable once created char cannot be changed
# ordered and can be indexed( has a fixed position starting at index 0)
# Slicable: start:end[2:4]
# built-in tools

# Creating strings

name = 'Diana'      # single quotes
city = "Nairobi"    # double quotes
empty = ''          # empty strring

print(type(name))

# Indexing in strings
# python : p=0, y=1, t=2, h=3, o=4, n=4 normal indexing

word = 'Moringa'
#print(word[0])
print(word[-1])
print(word[-2])
print(word[-3])
print(word[-4])
print(word[-5])
print(word[-6])
print(word[-7])

#Slicing Strings #string[start:end] # start is inclusive while the end is exclusive

word = 'Hello, World'
# 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11

print(word[0:6]) #index 0 to 5
print(word[7:]) # from 7 to the end
print(word[:6])  # from start to the 6th item
print(word[-5:]) # last 5 char
print(word[::-1]) # reverse string

# Combing strings # concentration of strings # joining strings together
# use of + or f-string format

# use of + sign
first = 'Hello'
last = 'World'

full_sentence = first + last    # Join strings
print(full_sentence)

#To ensure their is a space between the words
full_sentence = first + ", " + last
print(full_sentence)

name = 'Diana'
school = 'Moringa'

full_sentence = name + ", " + school
print(full_sentence)

full_sentence = 'My name is'+ ", " + name
print(full_sentence)

full_sentence = 'My name is' + ", " + name +" " +'and I\m a technical mentor at' +" " + school
print(full_sentence)

"""
Stripping
This means removing unwanted characters(usually spaces) from the beginning and/or the end of
a string
Python provides 3 in-built methods for stripping:
1. Strip(): Removes from both sides
2. lstrip(): Removes from the left(l means left; start)
3. rstrip(): Removes from the right(r means right;end)

"""
text = ' Karen'
print(text)
print(text.strip())
print(text.lstrip())

text2 = 'Kirui '
print(text2.rstrip())

text3 = '#Moringa#'
print(text3)
print(text3.strip('#'))

text4 = 'Moringa School'
print(text4)
print(text4.strip(" ")) # only works at the end and or begninning
"""
Split
The process of breaking a string into smaller parts or pieces(words) based on an operator
"""

# Use a split function: (individual words)
print(text4.split())

# replace function(easier than join)
print(text4)
print(text4.replace(' ',''))
#OR
print(''.join(text4.split()))

name = 'Moringa School'
print(name)
print(name.split())
print(type(name.split()))

date1 = '24-03-2026'
date2 = '24/03/2026'

# splitting the first date
print(date1)
print(date1.split('-'))


print(date2)
print(date2.split('/'))

#assignment
date3 = '24-03/2026'
print(date3)
print(date3.replace('-', ' ').replace('/',' ').split())
