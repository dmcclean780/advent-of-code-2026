file = open('Day2/input.txt', 'r')
input = file.read()
print(input)

mod = 6
distance = 0
current = 0
map = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}
for x in input:
    dest = map[x]
    if dest > current:
        distance += dest - current
    else:
        distance += mod - current + dest
    current = dest

print(distance)