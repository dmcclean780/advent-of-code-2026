file = open('Day4/example.txt', 'r')
input = file.read().splitlines()
print(input)
lengths = []
alphabet = 'roygbv'
for org_sequence in input:
    if '?' * len(org_sequence) == org_sequence:
        lengths.append(1)
        continue
    print(org_sequence)
    branches = ['']
    for ch in org_sequence:
        if ch in alphabet:
            branches = [b + ch for b in branches]
        elif ch == '?':
            branches = [b + letter for b in branches for letter in alphabet if letter in org_sequence]
    print("No of branches: ", len(branches))

    instruction_lengths = []
    instructions = []
    solved_branches = []
    for branch in branches:
        instruction = ''
        for i in range(len(branch)):
            instruction += branch[i]
            scale = len(branch) // len(instruction)
            remaining = len(branch) % len(instruction)
            result = instruction * scale + instruction[:remaining]
            if result == branch:
                instruction_lengths.append(len(instruction))
                solved_branches.append(branch)
                instructions.append(instruction)
                break
    print("best_branch: ", solved_branches[instruction_lengths.index(min(instruction_lengths))])
    print("best instruction: ", instructions[instruction_lengths.index(min(instruction_lengths))])
    print('\n')

    lengths.append(min(instruction_lengths))         


print("Lengths: ", lengths)
print("Sum of lengths: ", sum(lengths))