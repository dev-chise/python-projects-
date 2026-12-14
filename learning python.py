mary=23
#print(mary)
#weight=input("input your weight in kg: ")
#weight=int(weight)*2.20462
#print( "your weight in lbs = " + str(weight) + " lbs")

#STRINGS.
#course = "python for 'beginners'"
#print(course)
multiple_lines = '''  
hello john welcome 
to my email adress
'''
#print (multiple_lines)

#HOW TO GET INDEXES IN PYTHON  

#print(course[:])  # prints the first character
# we have start and end indexes 
#square bracket syntax is used to get indexes in python

name  = "john"
#print(name[1:-1]) # prints the second character to the second last character

#FORMATTED STRINGS 

first_name = "john"
last_name = "smith"
message= first_name + ' [' + last_name + '] is a coder'
#print(message)

msg = f'{first_name} {last_name} is a coder'
#print(msg)

#STRING METHODS  

coursee='python for beginners' 
print(len(coursee)) # prints out the number of characters in a string 
print(coursee.upper()) # prints out the string in uppercase
print(coursee.lower())
print(coursee.find('p')) # prints out the index of the first character in the string
print(coursee.replace('beginners', 'absolute beginners')) # replaces the word beginners with absolute beginners 
print('python' in coursee) # checks if the word python is in the string coursee and returns a boolean value 

#ARITHMETIC OPPERATIONS

print( 10/3) # prints out the result of the division
print( 10//3) # prints out the result of the division without the decimal 
print(10%3) # prints out the remainder of the division
print(10**3) # prints out the result of the exponentiation( ni kaa powerof )
print(10+3) # prints out the result of the addition
print(10-3) # prints out the result of the subtraction
print(10*3) # prints out the result of the multiplication

#AUGMENTED ASSIGNMENT OPPERATOR 

x=10
y= 12
#x= x+3
print(x)
x+=3 # augmented assignment operator
print(x)
y-=3
print(y)

#OPPERATOR PRECEDENCE 

z= 10 + 3 * 2
print(z)

#order of operations

# 1exponentiation
# 2 multiplication and division
# 3  addition and subtraction

 #math functions  

import math

a = -2.9
b=2.9
print ('ROUND: ' + str(round(a)))
print('ABSOLUTE: ' + str(abs(a))) # absolute always returns a postive number 
print ('MATH CEIL: ' + str (math.ceil(a)))#
print ('FLOOR: ' + str( math.floor(b))) #


# IF STATMENTS 

is_hot = False
is_cold=False

if is_hot:
    print('its  a hot day')
elif is_cold:
    print("put on your jacket")
else:
    print("its a lovely day")
print('enjoy your day :)')

#QUIZ
price=1000000
good_credit= False

if good_credit:
    print("need to put down: "+ str(round(price*0.1)))
else:
    print ('need to put down: '+ str(round(price*0.2)))

price2=1000000
has_good_credit= True

if has_good_credit:
    down_payment= price2*0.1

else:
    down_payment= price2*0.2
print(f"DOWN PAYMENT: ${round(down_payment)}")

# LOGICAL OPPERATORS 
has_high_income = True
has_high_credit = True
has_criminal_record = True 

if has_high_income and  has_high_credit and not has_criminal_record: # AND :Used when both conditions are true.
    print("ELIGIBLE FOR LOAN ")         # OR : used when one of the conditions is true.
                                        # NOT :change boll record from false to true 
else:
    print('NOT ELIGIBLE')
# try kuziinvert maina 

#COMPARISON OPPERSTORS 
temperature=30

if temperature>30:
    print('TEMPERATURE : its a hot day')
else:
    print(' TEMPERATURE : its not hot')

# > GREATER THAN 
# < LESS THAN 
#>= GREATER THAN OR EQUAL TO 
#<= LESS THAN OR EQUAL TO 
#== EQUAL TO 
#!= NOT EQUAL 

# QUIZ AT MAXIMUMNAME.PY

#WHILE LOOPS

i=1
while i <=5:
    print(i)
    print('*' *i)
    i = i +  1
print("done")

b=2
#while b<10: #print out multiple lines of the same number
#    print (b)
 #   b=b+1
 #  if b==7:
  #      print("done")
   #     break
#else:
 #       print("not done")
  #      break

# for loops
for item in "python, java c++":
    print(item)
for names in ["john", "mary", "susan"]:
    print(names)
for numbers in range(10):
    print(numbers)
for num in range (5,10):
    print(" yhey are " + str(num))
for nums in range(5,10,2):
    print(nums)

#nested loops 
for x in range (4):
    for y in range(3):
        print(f"({x},{y})")


# lists 
names= ['john', 'mary', 'susan']

print(names[0] )
print(names[-1]) # prints out the last item in the list
print(names[0:2]) # prints out the first two items in the list
names[0]='jane' # changes the first item in the list to jane
print(names[0])

big=[
    [1,3,4],
    [5,6,7]
]
print('this is equal to :'+ str(int(big[0][1]))) # prints out the second item in the first list
















