# no parameters, no return value

def print_welcome():
    print('Welcome To Python for DataScience')
    
    print_welcome()
    
# parameter and return value 
def square(numbers):
    return numbers * numbers  #or numbers **2
print(square(5))

result = square(9)
print(result)


# Default parameter values(assigning a default value to any parameter)
def greet(name, language ='English'):
    if language == 'English':
        print(f'Hello, {name}') #f is used to join strings
    elif language =='Swahili':
        print('Habari,{name}') 
        
greet('Diana')
greet('Alice')

# Tuples
cordinates = (-1.56678, 34.8946)
students = ('Alice', 20, 'Computer Science')
empty_tuple = ()
single_tuple = ('Diana',) #tuple
single_tuple = ('Dee') #string

# Accessing tuples
students = ('Alice', 20, 'Computer Science') #zero-based indexing to access elements in a tuple
print(students[0])
print(students[1])
print(students[2])
print(students[1:3])    #Slicing -start stop end where it will start at index 1 and stop at 3 where it is excluded
print(students[:2])

numbers = list[range (1,6)]
print(numbers)

# Accessing the list
scores = [72, 85, 90, 61, 78]
print(scores[0])    #first item
print(scores[-1])   #last item   
print(scores[1:4])  #items at 1,2,3
print(scores[:3])  #the first 3 items 
print(scores[2:1])  #items from index 2 to the end

# Modify lists
fruits = ['bananas', 'oranges', 'pinapple','apples']
print(fruits[2])
# Add items
fruits.append('avocado')  #Add to the end of the list
print(fruits)

fruits.insert(1, 'mangoes')  #specify the index  where it should be added
print(fruits)

#Remove items
fruits.remove('apples') #remove by value
print(fruits)

# Removes and returns the last items
popped = fruits.pop()
print(popped)

#Remove and return item at index
popped = fruits.pop(2)
print(popped)

del fruits[1] 
print(fruits)

#sort reverse,sort,len{},count{}

# list comprehension - a concise way of wtiting code
scores = [72, 85, 90, 61, 78]
passing = []

for score in scores:
    if score >= 70:
        passing.append(score)
        
print(passing)

# list comprehension
passing = [score for score in scores if score >= 70]
print(passing)
