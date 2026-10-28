"""
Vector map  (saved to explain later - latest Python lectures: functions, lists, aliasing)

Task: vector_map(M, v, n) - M is an n x n list of lists, v is a list of length n.
      u[i] = M[i][0]*v[0] + ... + M[i][n-1]*v[n-1]
      1. fruitful version     vector_map(M, v, n)         -> returns new list u
      2. non-fruitful version vector_map_update(M, v, n)  -> overwrites v, returns None

Example: M = [[1,2,3],[4,5,6],[7,8,9]], v = [10,11,12]  ->  [68, 167, 266]

Point to explain later: the update version must work from a COPY of v.
Overwriting v[0] first would corrupt v[0] for every later row (aliasing / mutation).
"""

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
vector = [10, 11, 12]

length = len(vector)


def vector_map(matrix, vector, length):
    u = []
    for i in range(length):
        u.append(0)
        for j in range(length):
            u[i] += matrix[i][j] * vector[j]

    return u


print("Fruitful")
result = vector_map(matrix, vector, 3) == [68, 167, 266]
# must be True
print(result)


def vector_map_update(matrix, vector, length):
    copy_vector = vector[:]
    for i in range(length):
        vector[i] = 0
        for j in range(length):
            vector[i] += matrix[i][j] * copy_vector[j]


vector_map_update(matrix, vector, 3)

print("Non-Fruitful")
print(vector == [68, 167, 266])
