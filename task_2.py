'''Problem Statement: Write a Python program that:
1.   Asks the user for a number as input.
2.   Uses the math module to calculate the:
      o   Square root of the number
      o   Natural logarithm (log base e) of the number
      o   Sine of the number (in radians)
3.   Displays the calculated results.
'''

# Solution 1 :
import math

a = float(input("Enter a number : "))

# Solution 2 :
root = math.sqrt(a)
log = math.log(a)
radian = math.sin(a)

# Solution 3 :
print("Square root : ", root)
print("Logarithm : ",log)
print("Sine : ",radian)