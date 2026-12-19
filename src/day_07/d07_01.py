import re

absolute_pattern = re.compile("([A-Z]+) is at (-?\\d+),(-?\\d+)")
relative_pattern = re.compile("([A-Z]+) is ([-+]?\\d+),([-+]?\\d+) from ([A-Z]+)")
between_pattern = re.compile("([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


def process_input(input):
    tracker = {}
    val = 0
    for line in input:
        tracker[val] = {"processed": False, "instruction": line}
        val = val + 1

    decoded_locations = {}

    changes = True
    while changes:
        changes = False

        for val, entry in tracker.items():
            if entry["processed"] is True:
                continue

            if "is at" in entry["instruction"]:
                location_matches = absolute_pattern.findall(entry["instruction"])
                assert len(location_matches) == 1
                match = location_matches[0]
                decoded_locations[match[0]] = {"x": int(match[1]), "y": int(match[2])}
                tracker[val]["processed"] = True
                changes = True
                continue

            if "from" in entry["instruction"]:
                location_matches = relative_pattern.findall(entry["instruction"])
                assert len(location_matches) == 1
                match = location_matches[0]
                other_key = match[3]
                if other_key in decoded_locations:
                    base_location = decoded_locations[other_key]
                    if "-" in match[1]:
                        x = base_location["x"] - int(match[1].replace("-", ""))
                    elif "+" in match[1]:
                        x = base_location["x"] + int(match[1].replace("+", ""))
                    else:
                        raise RuntimeError("oops")

                    if "-" in match[2]:
                        y = base_location["y"] - int(match[2].replace("-", ""))
                    elif "+" in match[2]:
                        y = base_location["y"] + int(match[2].replace("+", ""))
                    else:
                        raise RuntimeError("oops")

                    decoded_locations[match[0]] = {"x": x, "y": y}
                    tracker[val]["processed"] = True
                    changes = True
                    continue

            if "is between" in entry["instruction"]:
                location_matches = between_pattern.findall(entry["instruction"])
                assert len(location_matches) == 1
                match = location_matches[0]
                from_key = match[1]
                to_key = match[2]
                if from_key in decoded_locations and to_key in decoded_locations:
                    from_location = decoded_locations[from_key]
                    to_location = decoded_locations[to_key]
                    x = int((from_location["x"] + to_location["x"]) / 2)
                    y = int((from_location["y"] + to_location["y"]) / 2)
                    match = location_matches[0]
                    decoded_locations[match[0]] = {"x": x, "y": y}
                    tracker[val]["processed"] = True
                    changes = True
                    continue

    item = "SHOVEL"
    result = decoded_locations[item]
    return f"{result['x']},{result['y']}"
