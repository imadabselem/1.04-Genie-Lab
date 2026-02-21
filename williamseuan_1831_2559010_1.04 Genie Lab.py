print("Part I: Genie Program 1")
print("I am a genie, you have three wishes.")
question="What would you like to wish for? "
wish1=input(question)
wish2=input(question)
wish3=input(question)
print("Your wishes are: "+wish1+", "+wish2+", and "+wish3+".")
print("\n- - - - - - - - - - - - - - - - - - - -\n")

print("Part II: Genie Program 2")
print("I am a genie, you have three wishes.")
print(question,wish1)
print(question,wish2)
print(question,wish3)
wish_storage=wish1
wish1=wish2
wish2=wish3
wish3=wish_storage
print("Your wishes are: "+wish1+", "+wish2+", and "+wish3+".")
print("\n- - - - - - - - - - - - - - - - - - - -\n")

print("CHALLENGE:")
a=int(input("a="))
b=int(input("b="))

a=a-b
b=b+a
a=b-a

print("a is",a)
print("b is",b)
