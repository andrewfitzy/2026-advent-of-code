def process_input(input):
    seed = input[0].split(" ")[1]
    start = int(input[1].split(" ")[2])
    length = int(input[2].split(" ")[2])

    num_chars = 1
    password_string = list(seed)
    while len(password_string) <= start + length:
        selection = password_string[num_chars - 1 : num_chars - 1 + num_chars]
        selection.reverse()
        password_string.extend(selection)
        num_chars = num_chars + 1

    return "".join(password_string[start - 1 : (start + length - 1)])
