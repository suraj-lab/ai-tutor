"""
Codio - Two sequences
=====================

Read two lines, each a sequence of numbers with no repeats.
Print the numbers that are in the first sequence but NOT in the second,
in ascending order.

Two different loop shapes appear in this one solution:
  * conversion  -> POSITIONS loop, because it writes back into each slot
  * filtering   -> VALUES loop,    because it only reads and appends

Example
-------
Input : 20 4 45 6 10
        9 10 6 3
Output: 4 20 45

Test from a terminal
--------------------
    printf '20 4 45 6 10\\n9 10 6 3\\n' | python 18_two_sequences.py
"""
num = input()
num2 = input()

seq1 = num.split()
seq2 = num2.split()

for i in range(len(seq1)):
    seq1[i] = int(seq1[i])
for j in range(len(seq2)):
    seq2[j] = int(seq2[j])

new_seq = []
for x in seq1:
    if x not in seq2:
        new_seq.append(x)

new_seq.sort()

for x in new_seq:
    print(x, end=" ")
