file = open('Day1/input.txt', 'r')
input = file.read().splitlines()
input = [int(x) for x in input]
counts = {}
for i in range(len(input)):
    if input[i] not in counts:
        counts[input[i]] = 1
    else:
        counts[input[i]] += 1
sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=False)
answer = sorted_counts[0][0] * sorted_counts[1][0] * sorted_counts[2][0]
print(answer)