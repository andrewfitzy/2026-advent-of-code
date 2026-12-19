def build_pairs(seed):
    pairs = {}
    for from_pointer in range(0, len(seed)):
        for to_pointer in range(1, len(seed) + 1):
            to_index = (from_pointer + to_pointer) % len(seed)
            pair = f"{seed[from_pointer]}{seed[to_index]}"
            pairs[pair] = to_pointer
    return pairs


def process_input(input):
    input_line = input[0]
    pairs = build_pairs("roygbv")
    total = 0
    # dont forget r to start
    pair = f"r{input_line[0]}"
    total = pairs[pair]
    for pointer in range(1, len(input_line)):
        pair = f"{input_line[pointer - 1]}{input_line[pointer]}"
        total = total + pairs[pair]
    return total
