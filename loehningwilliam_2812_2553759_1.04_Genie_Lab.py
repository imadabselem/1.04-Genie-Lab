#Part 1: Genie Program 1

print("I am a Genie. You have three wishes")
inputQuestion = "What would you like to wish for?"
wish1 = input(inputQuestion)
wish2 = input(inputQuestion)
wish3 = input(inputQuestion)
print("Your wishes are",wish1,"-",wish2,"-",wish3)

#Part 2: Genie Program 2

print("I am a Genie. You have three wishes")
inputQuestion = "What would you like to wish for?"
wish1 = input(inputQuestion)
wish2 = input(inputQuestion)
wish3 = input(inputQuestion)
wish2Alpha = wish2
wish1Alpha = wish1
wish1 = wish3
wish2 = wish1Alpha
wish3 = wish2Alpha

print("Your wishes are",wish1,"-",wish2,"-",wish3)

#Chalange

a = 8
b = 5

a = a + b
b = a - b
a = a - b
print(a,b)
