"""Check the four new lectures' examples and tutor-written practice answers.

Run from the repo root:
python lectures/BUCI063H7/functional-review/verify.py
This is source-review code, not the learner's exercise implementation.
"""

import math
from typing import Callable, Iterator


def is_even(x):
    return x % 2 == 0


def double(x):
    return 2 * x


def square(x):
    return x * x


def sum_double_vector(vector):
    sum = 0
    for x in vector:
        sum += double(x)
    return sum


def sum_square_vector(vector):
    sum = 0
    for x in vector:
        sum += square(x)
    return sum


def sum_function_vector(f, vector):
    sum = 0
    for x in vector:
        sum += f(x)
    return sum


def vec_double(vector):
    result = []
    for x in vector:
        result.append(double(x))
    return result


def vectorize(f):
    def new_func(vector):
        result = []
        for x in vector:
            result.append(f(x))
        return result
    return new_func


def plus(x, y):
    return x + y


collection_a = (1, 2, 3)
collection_b = ['a', 'b', 'c']
assert [x for x in collection_a] == [1, 2, 3]
assert {x for x in collection_a} == {1, 2, 3}
assert [x for x in collection_a if x >= 2] == [2, 3]
assert [(x, y) for x in collection_a for y in collection_b] == [
    (1, 'a'), (1, 'b'), (1, 'c'),
    (2, 'a'), (2, 'b'), (2, 'c'),
    (3, 'a'), (3, 'b'), (3, 'c')]
assert [x ** 2 for x in collection_a] == [1, 4, 9]
assert [int(x) for x in '1 3 5 2 6'.split()] == [1, 3, 5, 2, 6]
assert [x for x in [1, 2, 3, 4] if is_even(x)] == [2, 4]
assert [x for x in (4, 1, 4)] == [4, 1, 4]
assert {x for x in (4, 1, 4)} == {1, 4}
assert [x * x for x in (1, 2, 3) if x >= 2] == [4, 9]
assert [(x, y) for x in (1, 2) for y in ['a', 'b']] == [
    (1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]
assert [int(x) for x in '7 2 9'.split()] == [7, 2, 9]
assert [x for x in [1, 2, 3, 4] if is_even(x)] == [2, 4]

vector_x = [1, 2, 3, 4]
assert sum_double_vector(vector_x) == 20
assert sum_square_vector(vector_x) == 30
assert sum_function_vector(double, vector_x) == 20
assert sum_function_vector(square, vector_x) == 30
assert sum_function_vector(math.sqrt, vector_x) == 6.146264369941973
assert vector_x == [1, 2, 3, 4]
assert vec_double(vector_x) == [2, 4, 6, 8]
vec_double = vectorize(double)
vec_square = vectorize(square)
assert vec_double([1, 2, 3]) == [2, 4, 6]
assert vec_square([1, 2, 3]) == [1, 4, 9]
assert vector_x == [1, 2, 3, 4]
assert sum_function_vector(double, [2, 5]) == 14
assert sum_function_vector(square, [2, 5]) == 29
assert vec_square([2, 5]) == [4, 25]
assert vec_double([2, 5]) == [4, 10]
assert sum_function_vector(square, []) == 0
assert vec_square([]) == []
assert sum_function_vector(double, [1.5, 2.5]) == 8.0

it_squares_x = (square(x) for x in [1, 3, 7, 8, 11])
assert next(it_squares_x) == 1
assert next(it_squares_x) == 9
assert list(it_squares_x) == [49, 64, 121]
it = (square(x) for x in [1, 2])
assert next(it) == 1
assert next(it) == 4
try:
    next(it)
except StopIteration:
    pass
else:
    raise AssertionError('Exhausted generator did not raise StopIteration')
assert list(square(x) for x in [1, 2]) == [1, 4]
assert set(square(x) for x in [1, 2]) == {1, 4}
assert tuple(square(x) for x in [1, 2]) == (1, 4)
assert list(iter({1, 2, 3})) == list({1, 2, 3})
assert list(square(x) for x in range(0, 6, 2)) == [0, 4, 16]
it = (x * x for x in [1, 2])
assert next(it) == 1
assert list(it) == [4]
assert list(it) == []
try:
    next(range(3))
except TypeError:
    pass
else:
    raise AssertionError('range was unexpectedly an iterator')
it: Iterator[int] = (square(x) for x in [1, 2, 3])
assert next(it) == 1
f: Callable[[int], int] = double
assert f(3) == 6

assert list(map(plus, [1, 2, 3], [5, 6, 7])) == [6, 8, 10]
assert list(filter(is_even, [1, 2, 3, 4, 5])) == [2, 4]
assert list(enumerate(['a', 'b', 'c'])) == [(0, 'a'), (1, 'b'), (2, 'c')]
assert list(zip(['a', 'b', 'c'], [0, 1, 2])) == [('a', 0), ('b', 1), ('c', 2)]
assert list(zip(['a', 'b', 'c'], [0, 1, 2], [5, 6, 7])) == [
    ('a', 0, 5), ('b', 1, 6), ('c', 2, 7)]
assert list(zip(['a', 'b', 'c'], [0, 1], [5, 6, 7])) == [('a', 0, 5), ('b', 1, 6)]
x = [5, 7, 3, 8, 1]
result = sorted(x)
assert result == [1, 3, 5, 7, 8]
assert x == [5, 7, 3, 8, 1]
x.sort()
assert x == [1, 3, 5, 7, 8]
assert list(map(plus, [2, 4], [10, 20])) == [12, 24]
assert list(filter(is_even, [1, 3, 5])) == []
assert list(enumerate(['x', 'y'])) == [(0, 'x'), (1, 'y')]
assert list(zip(['a', 'b'], [7])) == [('a', 7)]
assert sorted([3, 1, 2]) == [1, 2, 3]
assert list(filter(is_even, [1, 2, 3, 4, 5, 6])) == [2, 4, 6]
assert list(map(square, [1, 2, 3])) == [1, 4, 9]
assert list(filter(is_even, [1, 2, 3])) == [2]
try:
    map(plus(), [1, 2, 3], [5, 6, 7])
except TypeError:
    pass
else:
    raise AssertionError('Calling plus without arguments should fail')

print('PASS: lecture examples, practice computations, exhaustion and source-accuracy checks')
