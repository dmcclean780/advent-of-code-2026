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

def rebuild_grid(node, map, visited):
    """Rebuild the grid from the top left corner."""
    visited.add(node)
    row = [node]
    for neighbor in map[node]:
        if neighbor in visited:
            continue
        if neighbor in corners:
            row.append(neighbor)
            return row
        if neighbor in edges:
            return row + rebuild_grid(neighbor, map, visited)
    raise ValueError(f"dead end at {node}")

grid = []
top_left = corners[0]
grid.append(rebuild_grid(top_left, map, {top_left}))
seen = set(grid[0])
while len(grid) < len(grid[0]):  # square grid
    nxt = [next(n for n in map[p] if n not in seen) for p in grid[-1]]
    seen.update(nxt)
    grid.append(nxt)
print(grid)

pos = {n: (int(r), int(c)) for r, row in enumerate(grid) for c, n in enumerate(row)}
one = pos['1']
two = (pos['2'][0] - one[0], pos['2'][1] - one[1])
three = (pos['3'][0] - one[0], pos['3'][1] - one[1])
four = (pos['2026'][0] - one[0], pos['2026'][1] - one[1])

# Put one at new coord (11, 20)
one = (47, 30)
expected_two = (29, 59)
expected_three = (56, 35)

calculated_two = (one[0] + two[0], one[1] + two[1])
calculated_three = (one[0] + three[0], one[1] + three[1])
print(f"Calculated two: {calculated_two}, expected: {expected_two}, deta two: {two}")
print(f"Calculated three: {calculated_three}, expected: {expected_three}, deta three: {three}")

if calculated_two == expected_two and calculated_three == expected_three:
    calculated_four = (one[0] + four[0], one[1] + four[1])
    print(f"Calculated four: {calculated_four}")
if abs(calculated_two[0] - expected_two[0]) == abs(2*two[0]) and abs(calculated_two[1] - expected_two[1]) == abs(2*two[1]):
    print("Flip Grid")
    two = (-two[0], -two[1])
    three = (-three[0], -three[1])
    four = (-four[0], -four[1])

calculated_two = (one[0] + two[0], one[1] + two[1])
calculated_three = (one[0] + three[0], one[1] + three[1])
print(f"Calculated two: {calculated_two}, expected: {expected_two}, deta two: {two}")
print(f"Calculated three: {calculated_three}, expected: {expected_three}, deta three: {three}")

if calculated_two == expected_two and calculated_three == expected_three:
    calculated_four = (one[0] + four[0], one[1] + four[1])
    print(f"Calculated four: {calculated_four}")
   
