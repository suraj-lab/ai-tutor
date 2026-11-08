"""
Task: read an integer. Print "positive" if it is above 0, "zero" if it is 0, and "negative" if it is below 0.
Examples: input 5 -> positive, input 0 -> zero, input -3 -> negative
Check: press Ctrl+Shift+B in VS Code
"""
x = int(input())

if x > 0:
    print("positive")
elif x == 0:
    print("zero")
else:
    print("negative")
