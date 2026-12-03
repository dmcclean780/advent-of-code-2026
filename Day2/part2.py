file = open('Day2/input.txt', 'r')
input = file.read()
print(input)

mod = 6
distance = 0
current = 0
map = {
    'r': 6,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}
sorted_input = sorted(input, key=lambda x: map[x], reverse=True)
print(sorted_input)
for x in sorted_input:
    dest = map[x]
    if dest > current:
        distance += dest - current
    else:
        distance += mod - current + dest
    current = dest

print(distance)