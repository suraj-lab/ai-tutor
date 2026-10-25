"""
Codio - Number of distinct elements
===================================

Given a sequence of numbers already in ascending order, print how many
distinct values it contains. Sets are NOT allowed.

The sorted order is the whole trick: duplicates sit next to each other,
so you only ever compare an element with the one before it.

Example
-------
Input : 1 1 2 3 3
Output: 3

Test from a terminal
--------------------
    echo "1 1 2 3 3" | python 16_distinct_elements.py
"""
num = input()
nums = num.split()

count = 1

for i in range(1, len(nums)):

    if nums[i] != nums[i - 1]:
        count += 1

print(count)
