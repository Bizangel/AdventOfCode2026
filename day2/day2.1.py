with open('input.txt') as fhandle:
    program = fhandle.read().strip()


waypoints = "roygbv"
N = len(waypoints)
pos = 0

for next in program:
    next_index = waypoints.index(next)
    norm_position = pos % N

    if norm_position < next_index:
        dist_to_travel = next_index - norm_position
    elif norm_position == next_index: # has to do whole loop
        dist_to_travel = N
    else:
        # less
        dist_to_travel = (next_index + N) - norm_position

    pos += dist_to_travel

print(pos)


