from collections import deque

ROBOT = "@"
SHELTER = "S"
CHRYSTAL = "#"
SPACE = "."


def get_path(start, ends, plan):
    step_queue: deque = deque()
    step_queue.append((start[0], start[1], []))

    seen = set()
    while len(step_queue) > 0:
        step = step_queue.popleft()
        x = step[0]
        y = step[1]
        path = step[2]
        point = (x, y)
        if point in seen:
            continue
        seen.add(point)

        if (x, y) in ends:
            break

        moves = get_available_moves(x, y, plan)
        for move in moves:
            if move in seen:
                continue
            new_path = path.copy()
            new_path.append(move)
            new_step = (move[0], move[1], new_path)
            step_queue.append(new_step)

    return path


def get_available_moves(x, y, plan):
    available_moves = []
    if x - 1 >= 0 and CHRYSTAL != plan[y][x - 1]:
        # can move left
        available_moves.append((x - 1, y))

    if y - 1 >= 0 and CHRYSTAL != plan[y - 1][x]:
        # can move up
        available_moves.append((x, y - 1))

    if x + 1 < len(plan[y]) and CHRYSTAL != plan[y][x + 1]:
        # can move right
        available_moves.append((x + 1, y))

    if y + 1 < len(plan) and CHRYSTAL != plan[y + 1][x]:
        # can move down
        available_moves.append((x, y + 1))

    return available_moves


def get_instruction_count(plan):
    # plan to 2d array
    plan_map = []
    for line in plan:
        plan_map.append(list(line))

    # get atart poimts list
    # get end points set
    starts = []
    ends = set()
    for row in range(len(plan_map)):
        for col in range(len(plan_map[row])):
            if ROBOT == plan_map[row][col]:
                starts.append((col, row))
            if SHELTER == plan_map[row][col]:
                ends.add((col, row))

    # while there are start points
    total_length = 0
    while len(starts) > 0:
        start = starts.pop(0)
        path = get_path(start, ends, plan_map)
        total_length = total_length + len(path)

    return total_length


def process_input(input):
    input.append("")  # mini hack
    instruction_count = 1
    plan = []
    for line in input:
        if len(line) == 0:
            instruction_count = instruction_count * get_instruction_count(plan)
            plan.clear()
            continue
        plan.append(line)

    return instruction_count
