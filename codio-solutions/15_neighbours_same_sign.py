"""
Codio - Neighbours of same sign
===============================

Given a sequence of numbers, find and print the FIRST adjacent pair
that has the same sign. If there is no such pair, print NONE.

"Same sign" means both negative OR both positive.

No `break` allowed for this problem, so a flag variable does the work.

Example
-------
Input : -1 2 -3 -4 -5 1 2
Output: -3 -4

Test from a terminal
--------------------
    echo "-1 2 -3 -4 -5 1 2" | python 15_neighbours_same_sign.py
"""
num = input()
nums = num.split()

found = False

for i in range(len(nums) - 1):

    if not found and (
        (int(nums[i]) > 0 and int(nums[i + 1]) > 0)
        or (int(nums[i]) < 0 and int(nums[i + 1]) < 0)
    ):
        print(nums[i], nums[i + 1])
        found = True

if not found:
    print("NONE")
