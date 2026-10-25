"""
Codio - Swap min and max
========================

Given a sequence of numbers with no repeats, swap the smallest and the
largest element, then print the sequence.

You swap the SLOTS, not the values - which is why the search tracks the
INDEX of the minimum and maximum, not the values themselves.

Example
-------
Input : 5 7 3 2 1 6
Output: 5 1 3 2 7 6

Test from a terminal
--------------------
    echo "5 7 3 2 1 6" | python 17_swap_min_max.py
"""
s = input()
nums = s.split()

min_i = 0
max_i = 0

for i in range(len(nums)):

    if int(nums[i]) < int(nums[min_i]):
        min_i = i
    if int(nums[i]) > int(nums[max_i]):
        max_i = i

nums[min_i], nums[max_i] = nums[max_i], nums[min_i]

for x in nums:
    print(x, end=" ")
