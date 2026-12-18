# A recursion is a progeamming technique in which a function call itself to solve a problem.

def factorial(n):
    if(n==1 or n==0):
        return 1
    return n*factorial(n-1)

n = int(input("Enter a number: "))
print(f"the factorial of the number is: {factorial(n)}")