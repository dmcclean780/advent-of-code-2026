file = open('Day6/input.txt', 'r')
input = file.read().splitlines()
map = {}
for line in input:
    node = line.split('-')[0]
    items = line.split('-')[1].split(',')
    for existing_node, existing_items in map.items():
        if node in existing_items:
            items.append(existing_node)
    for item in items:
        if item in map:
            if node not in map[item]:
                map[item].append(node)
        else:
            map[item] = [node]
    if node in map:
        for item in items:
            if item not in map[node]:
                map[node].append(item)
    else:
        map[node] = items

corners = [x for x in map if len(map[x]) == 2]
edges = [x for x in map if len(map[x]) == 3]
print(corners)
print(edges)

def find_dimension(node, map, visited):
    """Pieces from node to the next corner, both included."""
    visited.add(node)
    for neighbor in map[node]:
        if neighbor in visited:
            continue
        if neighbor in corners:
            return 2                     # this piece + the corner
        if neighbor in edges:
            return 1 + find_dimension(neighbor, map, visited)
    raise ValueError(f"dead end at {node}")

height = 0
width = 0
top_left = corners[0]
width = find_dimension(map[top_left][0], map, {top_left}) + 1
height = find_dimension(map[top_left][1], map, {top_left}) + 1
half_width = width // 2
half_height = height // 2
print(f"Width: {width}")
print(f"Height: {height}")

def find_diagonal(node, map, steps):
    seen = set()  # earlier diagonal nodes and their neighbours
    for _ in range(steps):
        a, b = [n for n in map[node] if n not in seen]
        nxt = (set(map[a]) & set(map[b])) - {node}
        seen |= {node, *map[node]}
        node = nxt.pop()
    return node

print(find_diagonal(top_left, map, half_width))