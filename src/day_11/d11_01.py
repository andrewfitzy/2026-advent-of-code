def process_input(input):
    acc = 2026
    for line in input:
        parts = line.split(" ")

        if len(parts) == 9:
            if parts[7] == "<" and acc >= int(parts[8]):
                print(line)
                continue
            if parts[7] == ">" and acc <= int(parts[8]):
                print(line)
                continue
        # now we can apply the rest regardless
        operator = parts[3]
        if parts[4] == "acc" and operator == "-":
            acc = int(parts[2]) - acc
            continue
        if parts[4] == "acc" and operator == "+":
            acc = int(parts[2]) + acc
            continue
        if parts[2] == "acc" and operator == "-":
            acc = acc - int(parts[4])
            continue
        if parts[2] == "acc" and operator == "+":
            acc = acc + int(parts[4])
            continue

    return acc
