#Genie Program 1
print("I am a genie. You have three wishes")
wish_one = input("What would you like to wish for? ")
wish_two = input("What would you like to wish for? ")
wish_three = input("What would you like to wish for? ")
print("Your wishes are "+wish_one+", "+wish_two+", and "+wish_three)
#Genie Program 2
print("I am a genie. You have three wishes")
wish_one = input("What would you like to wish for? ")
wish_two = input("What would you like to wish for? ")
wish_three = input("What would you like to wish for? ")
three_saver = wish_three
two_saver = wish_two
one_saver = wish_one
wish_one = two_saver
wish_two = three_saver
wish_three = one_saver
print("Your wishes are "+wish_one+", "+wish_two+", and "+wish_three)
#Challenge
a = 2
b = 56
a = a + b #13
b = a + b #18
a = b - a
b = b - 2*a
print("The value of a is",a)
print("The value of b is",b)
