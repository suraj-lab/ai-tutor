"""
First and last occurrence

Input : fearful        Output: 0 4
         f

Test: printf 'fearful\\nf\\n' | python 19_first_last_occurrence.py
"""
s = input()
letter = input()

first = -1
last = -1

for i in range(len(s)):
    if s[i] == letter:
        if first == -1:
            first = i
        last = i

if first == -1:
    print(-1)
elif first == last:
    print(first)
else:
    print(first, last)
