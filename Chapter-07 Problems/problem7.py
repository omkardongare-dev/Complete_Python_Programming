'''
for n = 3
  *
 ***
***** 

Enter the number: 5
    *
   ***
  *****
 *******
*********

'''


n = int(input("Enter the number: "))

for i in range(1, n+1):
    print(" "* (n-i), end = "")
    print("*"* (2*i-1), end = "")
    print("")