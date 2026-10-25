"""
Dictionary of synonyms

Input : 3
        water liquid
        fire heat
        python java
        fire               Output: heat

Test: printf '3\\nwater liquid\\nfire heat\\npython java\\nfire\\n' | python 22_dictionary_of_synonyms.py
"""

n = int(input())

d = {}

for i in range(n):
    words = input().split()
    d[words[0]] = words[1]
    d[words[1]] = words[0]

word = input()

print(d[word])
