file = open('Day4/input.txt', 'r')
input = file.read().replace('\n', '').replace(' ', '')
print(input)
alphabet = 'roygbv'
for i in range(len(input)):
    blocks = []
    blocks = [input[j::i + 1] for j in range(i + 1)]
    valid_split = True
    for block in blocks:
        all_same = True
        character = block[0]
        for ch in block:
            if character == '?' and ch != '?':
                character = ch
            if ch != character and ch != '?':
                all_same = False
                break
        if not all_same:
            valid_split = False
            break
    if valid_split:
        print("length of instruction: ", i + 1)
        break