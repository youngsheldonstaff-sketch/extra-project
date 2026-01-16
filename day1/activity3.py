import math 

def cal_factorial():
    num = int(input("enter a number to calculate factorial:  "))
    fact = math.factorial(num)
    print ("the factorial is: ", fact)


cal_factorial()