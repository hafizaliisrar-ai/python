def factorial(number):
    a=1
    for i in range(1, number + 1):
        a=a*i
    print("Factorial of", number, "is", a)

factorial(5)
