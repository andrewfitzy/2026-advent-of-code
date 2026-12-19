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
    bounds = {"upper": -10, "lower": -10, "last_upper": -1, "last_lower": -1}
    upper_found = False
    lower_found = False

    # val = -500000010000

    # need a clever way to find the range
    for _ in range(0, 20):
        # print(bounds)
        if not upper_found:
            upper_value = find_inputs(input, bounds["upper"])
            # print(f"upper {upper_value}")
            if upper_value == 2026:
                # find upper value
                upper_found = True
            else:
                bounds["last_upper"] = bounds["upper"]
                bounds["upper"] = bounds["upper"] * 10

        lower_value = find_inputs(input, bounds["lower"])
        # print(f"lower {lower_value}")
        if lower_value != 2026 and not lower_found:
            # print("first")
            bounds["last_lower"] = bounds["lower"]
            bounds["lower"] = bounds["lower"] * 10
            continue
        if lower_value == 2026:
            # print("second")
            # find lower value
            lower_found = True
            bounds["last_lower"] = bounds["lower"]
            bounds["lower"] = bounds["lower"] * 10
            continue
        if lower_value != 2026 and lower_found:
            # lower is between lower and last_lower
            break
    print(f"{bounds}")
    return inputs
