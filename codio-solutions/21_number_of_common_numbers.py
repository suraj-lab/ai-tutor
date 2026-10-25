"""
Number of common numbers

Input : 5 3 3 10 40
        40 3 3 40 1 2      Output: 2

Test: printf '5 3 3 10 40\\n40 3 3 40 1 2\\n' | python 21_number_of_common_numbers.py
"""

num = input()
num2 = input()

seq1 = num.split()
seq2 = num2.split()

print(len(set(seq1) & set(seq2)))
