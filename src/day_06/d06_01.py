def build_graph(input):
    connections = {}
    for line in input:
        parts = line.split("-")
        from_node = parts[0]
        to_parts = parts[1].split(",")
        from_to_nodes = connections.get(from_node, set())
        from_to_nodes.update(to_parts)
        connections[from_node] = from_to_nodes
        for to_node in to_parts:
            to_from_nodes = connections.get(to_node, set())
            to_from_nodes.add(from_node)
            connections[to_node] = to_from_nodes
    return connections


def process_input(input):
    connections = build_graph(input)

    # remove nodes until we're left with 1
    while len(connections) > 1:
        deleteable = []
        deleted = False
        # check number of links for each node
        for link_number in range(1, 5):
            # get next group of nodes with fewest links
            for key, val in connections.items():
                if len(val) == link_number:
                    deleteable.append(key)
            while len(deleteable) > 0:
                to_delete = deleteable.pop()
                for item in connections[to_delete]:
                    connections[item].remove(to_delete)
                connections.pop(to_delete)
                deleted = True
            if deleted:
                # if items deleted well have new link
                # counts so process again from items
                # with 1 link
                break
    last_node = connections.popitem()
    return last_node[0]
