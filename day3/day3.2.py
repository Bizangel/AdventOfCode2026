from tqdm import tqdm
from itertools import combinations

with open('input.txt') as fhandle:
    grid = [[l for l in line] for line in fhandle.read().strip().splitlines()]

locs = set()
for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == "#":
            locs.add((i,j))

def tuplesum(A,B):
    return (A[0] + B[0], A[1] + B[1])

def rotate(A):
    return (-A[1], A[0])

squares = set()
for pos1, pos2 in combinations(locs, 2):
    direction = (pos2[0] - pos1[0], pos2[1] - pos1[1])

    # rotate
    direction = rotate(direction)
    pos3 = tuplesum(pos2, direction)
    # rotate again
    direction = rotate(direction)
    pos4 = tuplesum(pos3, direction)

    pos_locs = [pos1,pos2,pos3,pos4]
    pos_locs.sort()
    if all([pos in locs for pos in pos_locs]):
        squares.add(tuple(pos_locs))
    # direction = rotate(direction)
    # verifier = tuplesum(pos4, direction)
    # assert pos1 == verifier
print(len(squares))

