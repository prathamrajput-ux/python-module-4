Task 2 :

<br><br>
Problem Statement
<br>
Write a Python program that:
<br>
Defines a function named factorial that takes a number as an argument and calculates its factorial using a loop or recursion.
<br>
Returns the calculated factorial.
<br>
Calls the function with a sample number and prints the output.
<br>
<br>
Features
<br>
Implements the factorial logic using a custom function
<br>
Can be easily modified to use either loops or recursion
<br>
Beginner-friendly and demonstrates function usage in Python
<br>
<br>
-->How It Works
<br>
Define a function factorial(n)
<br>

If using loop → Multiply numbers from 1 to n.

<br>
If using recursion → Use the relation:
<br>

𝑛! = 𝑛×(𝑛−1)!
<br>

n! = n×(n−1)!
<br>

Call the function with a sample number (e.g., 5).
<br>

Print the factorial result.
<br>
<br>

-->Example Run
<br>

Factorial of 5 is: 120
<br>
<br>

--> Notes
<br>

Factorial is defined only for non-negative integers.
<br>

By definition:
<br>
<br>


0! = 1
<br>

Negative numbers do not have a factorial.
<br>
<br>

--> Requirements
<br>

Python 3.x
<br>

▶️ How to Run
<br>

Save the file as factorial.py
<br>

Open terminal/command prompt in the same folder
<br>
<br>

Run the program:
<br>

python factorial.py
<br>
<br>

<br>

<br>

<br>
Task 2 : 
<br>
<br>

Write a Python program that:
<br>

Asks the user for a number as input.
<br>

Uses the math module to calculate the:
<br>

Square root of the number
<br>

Natural logarithm (log base e) of the number
<br>

Sine of the number (in radians)
<br>

Displays the calculated results.
<br>
<br>

--> Features
<br>

Uses Python’s built-in math module
<br>

Handles floating-point numbers as input
<br>

Calculates commonly used mathematical functions
<br>

Beginner-friendly and easy to understand
<br>
<br>

--> How It Works
<br>

The program first imports the math module.
<br>

It asks the user to input a number.
<br>
<br>

-->It calculates:
<br>

Square root → math.sqrt()
<br>

Natural log → math.log()
<br>

Sine (radians) → math.sin()
<br>

Finally, it prints the results in a readable format.
<br>
<br>

--> Example Run
<br>

Enter a number: 10
<br>

Square root of 10.0 is: 3.1622776601683795
<br>

Natural logarithm of 10.0 is: 2.302585092994046
<br>

Sine of 10.0 is: -0.5440211108893698
<br>
<br>

--> Notes
<br>

math.sqrt() and math.log() work only for positive numbers.
<br>

If the input is negative or zero, the program will raise a ValueError.
<br>

You can add error handling (try-except) to make it more robust.
<br>
<br>

--> Requirements
<br>
<br>

Python 3.x
<br>

--> How to Run
<br>

Save the file as math_operations.py

Open a terminal or command prompt in the same folder

Run the program:
