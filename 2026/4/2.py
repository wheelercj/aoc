import sys

with open(sys.argv[1]) as file:
    barcode = "".join(file.read().splitlines())

min_sequence_len: int | None = None
sequence_len = 1
while sequence_len <= len(barcode):
    it_works = True
    for i, ch1 in enumerate(barcode):
        j = i + sequence_len
        while j < len(barcode):
            ch2 = barcode[j]
            if ch1 != ch2:
                if ch1 == "?":
                    ch1 = ch2
                elif ch2 != "?":
                    it_works = False
                    break
            j += sequence_len
        if not it_works:
            break
    if it_works:
        min_sequence_len = min(min_sequence_len or sequence_len, sequence_len)
    sequence_len += 1

print(min_sequence_len)
