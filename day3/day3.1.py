from tqdm import tqdm

with open('input.txt') as fhandle:
    grid = [[l for l in line] for line in fhandle.read().strip().splitlines()]


def within_bounds(i,j):
    return 0 <= i and i < len(grid) and 0 <= j and j < len(grid[0])

def check_square(x,y, size):
    # i,j is top left
    corners = [(x,y), (x+size, y), (x+size, y+size), (x,y+size)]
    cornervals = [grid[i][j] for i,j in corners if within_bounds(i,j)]

    return len(cornervals) == 4 and all([i == '#' for i in cornervals])


res = 0
for square_size in tqdm(range(1,max(len(grid),len(grid[0])))):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            res += check_square(i,j, square_size)

print(res)




