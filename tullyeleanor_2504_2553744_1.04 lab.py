#program 1
print('I am a genie. You have three wishes')
wish1=input("What would you like to wish for?")
wish2=input("What would you like to wish for?")
wish3=input("What would you like to wish for?")
print('Your wishes are',str(wish1)+',',wish2,"and",wish3)
#program 2
question="What would you like to wish for?"
print('I am a genie. You have three wishes')
wish1=input(question)
wish2=input(question)
wish3=input(question)
bin1=wish1
bin3=wish3
wish1=wish2
wish2=bin3
wish3=bin1
print('Your wishes are',str(wish1)+',',wish2,"and",wish3)
#challenge
a=8
b=5
a=a*b
b=a/b
a=a/b
print('a is:',a,'and b is:',b)
