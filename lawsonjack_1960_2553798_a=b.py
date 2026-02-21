# part 1 on seperate lines
print ("I am a genie. You have three wishes!")
wish1 = input ("What would you like to wish for?")
wish2 = input ("What would you like to wish for?")
wish3 = input ("What would you like to wish for?")
print ("Your wishes are "+wish1+", "+wish2+" and "+ wish3+"." )
# part 2 the thingy on 1 line and stuff

#.forbidden code
#print("I am a genie. You have three wishes!")
#wishes=[input("what would you like to wish for?")for i in range(3)]
#wish_1, wish_2, wish_3 = wishes
#print("Your wishes are "+wish_2+", "+wish_3+" and "+ wish_1 + ".")

print("I am a genie. You have three wishes!")
prompt="What would you like to wish for?"
wish_1=input(prompt)
wish_2=input(prompt)
wish_3=input(prompt)
wish_1=wish_2
wish_2=wish_3
wish_3=wish_1
print("Your wishes are "+wish_1+", "+wish_2+" and "+ wish_3 + ".")

# part 3 the a and b thingy

#.forbidden code
#a=8;b=5;a,b=b,a
#print("a is "+str(a)+" b is "+str(b))

a=7
b=3
print("a is "+str((a+b)-a)+" b is "+str((a+b)-b))
