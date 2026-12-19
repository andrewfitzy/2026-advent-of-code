def count_squares(map, x, y):
    square_count = 0

    increment = range(1, min(len(map), len(map[y])))
    for val in increment:
        if len(map[y]) == x + val or len(map) == y + val:
            break
        if map[y][x + val] == "#" and map[y + val][x] == "#" and map[y + val][x + val] == "#":
            square_count = square_count + 1

    return square_count


def process_input(mapp):
    squares = 0
    for y in range(len(mapp)):
        for x in range(len(mapp[y])):
            if mapp[y][x] == "#":
                squares = squares + count_squares(mapp, x, y)
    return squares
