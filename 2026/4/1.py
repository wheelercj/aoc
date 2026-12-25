import sys

with open(sys.argv[1]) as file:
    lines = file.read().splitlines()


def get_min_instructions(sequence: str, barcode: str, letters: set[str]) -> int:
    if sequence:
        it_works = True
        i = 0
        for ch in barcode:
            if ch != sequence[i] and ch != "?":
                it_works = False
                break
            i = (i + 1) % len(sequence)

        if it_works:
            return len(sequence)

    if barcode[len(sequence)] == "?":
        min_length = 999999999999
        for letter in letters:
            length = get_min_instructions(sequence + letter, barcode, letters)
            if length:
                min_length = min(min_length, length)
        return min_length
    else:
        return get_min_instructions(sequence + barcode[len(sequence)], barcode, letters)


total = 0
for barcode in lines:
    letters = set(barcode)
    try:
        letters.remove("?")
    except KeyError:
        pass

    if len(letters) <= 1:
        total += 1
    else:
        total += get_min_instructions("", barcode, letters)

print(total)
