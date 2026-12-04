file = open('Day3/input.txt', 'r')
input = file.read().splitlines()
squares = 0
points = []
found_squares = set()
for i in range(len(input)):
    for j in range(len(input[i])):
        if input[i][j] == '#':
            points.append((i, j))

print(len(points))
computed_pairs = set()
for point_A in points:
    for point_B in points:
        if point_A != point_B and frozenset([point_A, point_B]) not in computed_pairs:
            print("Checking points: ", point_A, point_B)
            point_C = (point_A[0] + (point_B[1] - point_A[1]), point_A[1] - (point_B[0] - point_A[0]))
            if point_C in points:
                #print("Square found with points: ", point_A, point_B, point_C)
                point_D = (point_B[0] + (point_B[1] - point_A[1]), point_B[1] - (point_B[0] - point_A[0]))
                if point_D in points:
                    #print("Square found with points: ", point_A, point_B, point_C, point_D)
                    if frozenset([point_A, point_B, point_C, point_D]) not in found_squares:
                        squares += 1
                        found_squares.add(frozenset([point_A, point_B, point_C, point_D]))
        computed_pairs.add(frozenset([point_A, point_B]))
print("Total squares found: ", squares)




