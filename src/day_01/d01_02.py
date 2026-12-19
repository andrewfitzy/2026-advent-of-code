def process_input(input):
    tracker = {}
    for line in input:
        val = int(line)
        count = tracker.get(val, 0)
        count = count + 1
        tracker[val] = count
    # find top 3
    id_list = []
    for key, val in tracker.items():
        id_list.append((val, key))

    sorted_id_list = sorted(id_list, key=lambda tup: tup[0], reverse=True)

    total = 1
    for _ in range(0, 3):
        item = sorted_id_list.pop(-1)
        total = total * item[1]
    return total
