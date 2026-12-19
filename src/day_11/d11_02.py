"""
acc = acc + X
acc = X - acc
acc = ... if acc < Y
acc = ... if acc > Y


"""


def find_inputs(input, acc_in):
    acc = acc_in
    for line in input:
        parts = line.split(" ")

        if len(parts) == 9:
            if parts[7] == "<" and acc >= int(parts[8]):
                continue
            if parts[7] == ">" and acc <= int(parts[8]):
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
        raise RuntimeError("encountered unknown line format")
    return acc


def process_input(input):
    inputs = []
    # need to find the magic range here
    for i in range(-550, 550):
        value = find_inputs(input, i)
        # print(f"{i}   {value}")
        if value == 2026:
            inputs.append(i)
    return inputs
