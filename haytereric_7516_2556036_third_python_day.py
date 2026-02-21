a = 4
b = 7
c = a
a = b
b = c
print("The value of a is ", a)
print("The value of b is ", b)

#1.04 Genie Lab

#Part 1: Genie program 1
#print("I am a genie. You have three wishes")
#a = input("What would you like to wish for?")
#b = input("What would you like to wish for?")
#c = input("What would you like to wish for?")
#print("Your wishes are", a, b,"and", c)

#Part 2: Genie program 2
#Copied code from part 1:
d = "What would you like to wish for?"
print("I am a genie. You have three wishes")
a = input(d)        
b = input(d)
c = input(d)
e = a
a = b
b = c
c = e
print("Your wishes are", a, b,"and", c)

#Challenge: The following commented code swaps the values of a and b
# z and y serve in place of a and b respectivly

#y =(z-y)+y
#z =(y-z)+z             
