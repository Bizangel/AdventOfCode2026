with open('input.txt') as fhandle:
    program = fhandle.read().strip()


waypoints = "roygbv"
N = len(waypoints)
pos = 0


counts = {let : 0 for let in waypoints}
for x in program:
    counts[x] += 1

while any([x > 0 for x in counts.values() ]):

    norm_pos = pos % N
    #print("at: ", norm_pos, " ", waypoints[norm_pos])
    bestlist = [waypoints[(norm_pos - i + N) % N ] for i in range(N) ]

    for i, best in enumerate(bestlist):
        if counts[best] > 0:
            counts[best] -= 1
            pos += (N - i)
            break

print(pos)







