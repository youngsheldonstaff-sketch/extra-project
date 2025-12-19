

def argumentFunction(a, b):
    """Return the sum of a and b."""
    return a + b


if __name__ == "__main__":
    # Read two integers from input (separated by space) and print their sum
    a, b = map(int, input("Enter two integers separated by space: ").split())
    print(argumentFunction(a, b))
