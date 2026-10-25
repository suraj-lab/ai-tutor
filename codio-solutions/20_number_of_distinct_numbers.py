"""
Number of distinct numbers

Input : 5 3 2 3 2 4        Output: 4

Test: echo "5 3 2 3 2 4" | python 20_number_of_distinct_numbers.py
"""

num = input()
nums = num.split()

print(len(set(nums)))
