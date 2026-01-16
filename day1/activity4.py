import math


try:

    int1 = int(input("enter the radius of the circle:  "))
           

    area = math.pi *int1**2

    print ("the area of the circle is: ",area)
except ValueError:
    print("only numericals are allowed please try again (Error: 1000555555555555)")