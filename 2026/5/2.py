import sys

with open(sys.argv[1]) as file:
    buttons_s = file.read().strip()

buttons: list[str] = []
for s in buttons_s.split(" "):
    buttons.append(s.strip("[]"))


def press(button: str, value: int) -> int:
    if "*" in button:
        new_value = value * int(button[1:])
        return new_value if len(str(new_value)) <= 4 else value
    elif "/" in button:
        return value // int(button[1:])
    elif "->" in button:
        a, b = button.split("->")
        return int(str(value).replace(a, b))
    elif button == "oct":
        new_value = int(oct(value)[2:])
        return new_value if len(str(new_value)) <= 4 else value
    elif button == "bksp":
        if len(str(value)) == 1:
            return 0
        else:
            return int(str(value)[:-1])
    else:
        new_value = int(str(value) + button)
        return new_value if len(str(new_value)) <= 4 else value


reachable: set[int] = set()
stack: list[int] = [0]
while stack:
    value = stack.pop()
    for button in buttons:
        next_value = press(button, value)
        if next_value == value or next_value in reachable:
            continue
        reachable.add(next_value)
        stack.append(next_value)

print(sum(reachable))
