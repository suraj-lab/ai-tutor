"""
Codio - Even positions
======================

Read a single line of numbers separated by spaces.
Print one line with the elements at the even positions.

The first element is position 0, so "even positions" means
indexes 0, 2, 4, ...

Example
-------
Input : 13 4 23 4 5 6
Output: 13 23 5

Test from a terminal
--------------------
    echo "13 4 23 4 5 6" | python 14_even_positions.py
"""
s = input()

numbers = s.split()

for i in range(len(numbers)):
    if i % 2 == 0:
        print(numbers[i], end=" ")
