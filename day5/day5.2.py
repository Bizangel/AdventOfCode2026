from collections import deque

with open('input.txt', 'r') as fhandle:
    buttons = [x.strip() for x in fhandle.read().strip().replace("[", "").split("]") if len(x.strip()) > 0]


def apply(state: str, button: str) -> str:
    if len(button) == 1: # append
        return str(int(str(state) + str(button)))
    elif button[0] == "*":
        return str(int(state)*int(button[1]))
    elif button[0] == "/":
        return str(int(state)//int(button[1]))
    elif '->' in button:
        a,b = button.split('->')
        return state.replace(a,b)
    elif button == 'oct':
        return str(int(oct(int(state))[2:]))
    elif button == "bksp":
        trimmed = state[:-1]
        if len(trimmed) == 0:
            return '0'
        else:
            return trimmed
    raise ValueError("Invalid button: ", button)


# bfs state search
visited = set()
que = deque(['0'])

while len(que) > 0:
    curr = que.pop()

    if curr in visited:
        continue

    visited.add(curr)

    possible = [apply(curr, button) for button in buttons]
    possible = [x for x in possible if x not in visited]
    possible = [x for x in possible if len(x) <= 4]

    for x in possible:
        que.append(x)

print(sum([int(x) for x in visited]))
