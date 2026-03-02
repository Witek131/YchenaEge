from itertools import *

def f(x, y, z, w):
    # выражение из задания
    return


for a, b, c, d in product([0, 1], repeat=4):
    rows = [(a, 0, 0, 1), (1, b, 0, c), (0, 1, d, 1)]
    valu = [1, 1, 1]

    if len(set(rows)) != len(rows):
        continue
    for perm in permutations('xyzw'):
        if all([f(**dict(zip(perm, row))) == val for row, val in zip(rows, valu)]):
            print(perm)

# from itertools import *
#
# def f(x, y, z, w):
#     # выражение из задания
#     return ((not x) or (not y)) and (not(y == z)) and (not w)
#             # (not(x and y)) or (y!=z) and (not w))
#
#
# for a, b, c, d in product([0, 1], repeat=4):
#     rows = [(a, 0, 0, 1), (1, b, 0, c), (0, 1, d, 1)]
#     valu = [1, 1, 1]
#
#     if len(set(rows)) != len(rows):
#         continue
#     for perm in permutations('xyzw'):
#         if all([f(**dict(zip(perm, row))) == val for row, val in zip(rows, valu)]):
#             print(perm)



# from itertools import *
#
# def f(x, y, z, w):
#     # выражение из задания
#     return (not x or (not y)) and(not(y==z)) and w
#
#
# for a, b, c, d, e in product([0, 1], repeat=5):
#     rows = [(a, 0, 0, 1), (0, b, 0, c), (1, 0, e, 1)]
#     valu = [1, 1, 1]
#     if len(set(rows)) != len(rows):
#         continue
#     for perm in permutations('xyzw'):
#         if all([f(**dict(zip(perm, row))) == val for row, val in zip(rows, valu)]):
#             print(perm)
# from itertools import *
#
# def f(x, y, z, w):
#     # выражение из задания
#     return (x or y) and (not(y==z)) and(not w)
#
#
# for a, b, c, d, e in product([0, 1], repeat=5):
#     rows = [(1, a, 1, b), (0, 1, c, 0), (d, 1, 1, 0)]
#     valu = [1, 1, 1]
#     if len(set(rows)) != len(rows):
#         continue
#     for perm in permutations('xyzw'):
#         if all([f(**dict(zip(perm, row))) == val for row, val in zip(rows, valu)]):
#             print(perm)

# from itertools import *
#
# def f(x, y, z, w):
#     # выражение из задания
#     return (not x and(not y))or (x==z) or w
#
#
# for a, b, c, d in product([0, 1], repeat=4):
#     rows = [(1, 1,a,b), (c,d , 1, 0), (0, 1, 1, 0)]
#     valu = [0, 0, 0]
#     if len(set(rows)) != len(rows):
#         continue
#     for perm in permutations('xyzw'):
#         if all([f(**dict(zip(perm, row))) == val for row, val in zip(rows, valu)]):
#             print(perm)
# from itertools import *
#
# def f(x, y, z, w):
#     # выражение из задания
#     return not(w <= (x==y))and(z<=x)
#
#
# for a, b, c, d, e in product([0, 1], repeat=5):
#     rows = [(a, 0, 1, 0), (0, b, c, 0), (d, 1, 1, e)]
#     valu = [1, 1, 1]
#     if len(set(rows)) != len(rows):
#         continue
#     for perm in permutations('xyzw'):
#         if all([f(**dict(zip(perm, row))) == val for row, val in zip(rows, valu)]):
#             print(perm)


# from itertools import product
# for x,y,z,w in product((0,1), repeat=4):
#     f = not( x<=w) or (y==z) or y
#     if f == 0:
#         print(x, y,z,w)


# from itertools import *
#
# for x,y,z,w in product((0, 1), repeat=4):
#     f = (not x) or y or ((not z) and w)
#     if f == 0:
#         print(x,y,z,w)



# from itertools import *
#
# for x,y,z,w in product((0, 1), repeat=4):
#     f = ((w<=y)<=x) or (not z)
#     if f == 0:
#         print(x,y,z,w)



# for x in range(2):
#     for y in range(2):
#         for z in range(2):
#             for w in range(2):
#                 f = (((w == z) or (not(y<=w)) or (not(x))) == 0)
#                 if f:
#                     print(x,y,z,w)