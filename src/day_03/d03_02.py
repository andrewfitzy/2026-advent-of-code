def count_squares(map, x, y):
    sc = 0

    # first check well aligned squares
    inc = range(1, min(len(map), len(map[y])))
    for val in inc:
        if len(map[y]) == x + val or len(map) == y + val:
            break
        if map[y][x + val] == "#" and map[y + val][x] == "#" and map[y + val][x + val] == "#":
            sc = sc + 1

    # now check "squares"
    # go through x+1, y+1 to len(x) len(y)
    x_range = range(1, len(map[y]) - x)
    y_range = range(1, len(map) - y)
    for y_inc in y_range:
        for x_inc in x_range:
            # calculate top right (tr)
            tr_x = x + x_inc
            tr_y = y + y_inc
            if map[tr_y][tr_x] == "#":
                # now where are the other 2 corners
                # calculate bottom right (br)
                br_x = tr_x - y_inc
                br_y = tr_y + x_inc
                if (
                    br_x >= 0
                    and br_x < len(map)
                    and br_y >= 0
                    and br_y < len(map)
                    and map[br_y][br_x] == "#"
                ):
                    # calculate bottom left (bl)
                    bl_x = br_x - x_inc
                    bl_y = br_y - y_inc
                    if (
                        bl_x >= 0
                        and bl_x < len(map)
                        and bl_y >= 0
                        and bl_y < len(map)
                        and map[bl_y][bl_x] == "#"
                    ):
                        sc = sc + 1
    return sc


def process_input(input):
    squares = 0
    for y in range(len(input)):
        for x in range(len(input[y])):
            if input[y][x] == "#":
                squares = squares + count_squares(input, x, y)
    return squares
