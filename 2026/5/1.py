import sys

with open(sys.argv[1]) as file:
    buttons_s = file.read().strip()

buttons: list[str] = []
for s in buttons_s.split(" "):
    buttons.append(s.strip("[]"))


def press(button: str, value: int) -> int:
    if "*" in button:
        return value * int(button[1:])
    elif "/" in button:
        return value // int(button[1:])
    elif "->" in button:
        a, b = button.split("->")
        return int(str(value).replace(a, b))
    elif button == "oct":
        return int(oct(value)[2:])
    elif button == "bksp":
        if len(str(value)) == 1:
            return 0
        else:
            return int(str(value)[:-1])
    else:
        return int(str(value) + button)


reachable: set[int] = set()
for button1 in buttons:
    for button2 in buttons:
        for button3 in buttons:
            reachable.add(press(button1, press(button2, press(button3, 0))))

print(sum(reachable))
