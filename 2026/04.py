barcodes = []

file_path = "data/04.txt"
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        barcodes.append(line.strip())

def shortest_pattern(barcode):
    n = len(barcode)
    for length in range(1, n+1):
        valid = True
        for slot in range(length):
            expected = None
            for idx in range(slot, n, length):
                ch = barcode[idx]
                if ch == "?":
                    continue
                if expected is None:
                    expected = ch
                elif expected != ch:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            return length
    return n

result = 0

# P1

for barcode in barcodes:
    result += shortest_pattern(barcode)

print("Part 1: " + str(result))

# P2

gigacode = ''.join(str(barcode) for barcode in barcodes)
print("Part 2: " + str(shortest_pattern(gigacode)))