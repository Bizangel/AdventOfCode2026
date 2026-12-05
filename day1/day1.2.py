with open('input.txt') as fhandle:
    contents = fhandle.read()


ids = [int(x) for x in contents.strip().split("\n")]

counts = {}

for x in ids:
    counts[x] = counts.get(x,0) + 1


top3 = sorted(counts.keys(), key=lambda x: counts[x], reverse=False)[:3]

res = top3[0] * top3[1] * top3[2]
print(res)
