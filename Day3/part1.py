file = open('Day3/input.txt', 'r')
input = file.read().splitlines()
print(input)
origins = []
squares = 0


def explore_left(i, j, input, width, height):
    print("Exploring left from: ", i, j)
    if input[i][j - width] == '#' and input[i - height][j] == '#' and width == height:
        print("Tree found at: ", i, j - width)
        global squares
        squares += 1

def explore_down(i, j, input, width):
    for k in range(1, len(input) - i):
        if input[i + k][j] == '#':
            height = k
            explore_left(i + k, j, input, width, height)
                

def explore_right(i, j, input):
    for k in range(1, len(input[i]) - j):
        if input[i][j + k] == '#':
            width = k
            explore_down(i, j + k, input, width)
    

for i in range(len(input)):
    for j in range(len(input[i])):
        if input[i][j] == '#':
            origins.append((i, j))
            explore_right(i, j, input)
print(origins)
print(squares)
