from copy import deepcopy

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


reached = set(['0'])

ITERATIONS = 3
for i in range(ITERATIONS):
    sofar = deepcopy(reached)
    for state in sofar:
        for button in buttons:
            reached.add(apply(state, button))


print(sum(sorted([int(x) for x in reached])))



# Tests
assert apply('0', '0') == '0'
assert apply('0', '9') == '9'
assert apply('99', '9') == '999'
assert apply('0', '*9') == '0'
assert apply('3', '*4') == '12'
assert apply('12', '*0') == '0'
assert apply('12', '*4') == '48'
assert apply('12', '/4') == '3'
assert apply('3', '/4') == '0'
assert apply('4', '/4') == '1'
assert apply('464', '4->5') == '565'
assert apply('0', '0->8') == '8'
assert apply('0', 'oct') == '0'
assert apply('123', 'oct') == '173'
assert apply('173', 'oct') == '255'
assert apply('173', 'bksp') == '17'
assert apply('17', 'bksp') == '1'
assert apply('9', 'bksp') == '0'
assert apply('0', 'bksp') == '0'