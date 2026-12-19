import itertools


def build_pairs(seed):
    pairs = {}
    for from_pointer in range(0, len(seed)):
        for to_pointer in range(1, len(seed) + 1):
            to_index = (from_pointer + to_pointer) % len(seed)
            pair = f"{seed[from_pointer]}{seed[to_index]}"
            pairs[pair] = to_pointer
    return pairs


def get_most_expensive_order():
    pairs = build_pairs("roygbv")
    most_expensive_combo = []
    most_expensive_cost = 0
    permutations = list(itertools.permutations(list("roygbv")))
    for permutation in permutations:
        combo_cost = 0
        for pointer in range(1, len(permutation)):
            pair = f"{permutation[pointer - 1]}{permutation[pointer]}"
            combo_cost = combo_cost + pairs[pair]
        if combo_cost > most_expensive_cost:
            most_expensive_cost = combo_cost
            most_expensive_combo = permutation

    return most_expensive_combo


def process_input(input):
    input_line = input[0]
    # should return
    # r v b g y o
    most_expensive_combo = get_most_expensive_order()

    reordered_input = []
    for target in most_expensive_combo:
        for letter in input_line:
            if letter == target:
                reordered_input.append(letter)

    pairs = build_pairs("roygbv")
    # dont forget r to start
    total = 0
    pair = f"r{reordered_input[0]}"
    total = pairs[pair]
    for pointer in range(1, len(reordered_input)):
        pair = f"{reordered_input[pointer - 1]}{reordered_input[pointer]}"
        total = total + pairs[pair]
    return total
