try:
    i = int(input("enter a number only: "))

    print ("the num you entered is:  ",i)
except ValueError:
    print("only integers are allowed (Error: 10004)")


