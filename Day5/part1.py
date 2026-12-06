file = open('Day5/input.txt', 'r')
input = file.read().split(' ')
input = [x.replace('[', '').replace(']', '') for x in input]
print(input)
numbers = [int(x) for x in input if x.isnumeric()]
operators = [x for x in input if not x.isnumeric()]
all_items = numbers + operators
numbers += [0]

print(all_items)
print(numbers)
print(operators)

def my_oct(n):
    x = oct(n)
    return int(format(n, 'o'))

def bksp(n):
    return int(str(n)[:-1]) if len(str(n)) > 1 else 0

def replace(n, d, x):
    return int(str(n).replace(str(x), str(d)))

def div_floor(n, d):
    return n // d

def mult(n, d):
    return n * d

def resolve_op(n, op):
    if isinstance(op, int):
        return int(str(n) + str(op))
    elif op == 'oct':
        return my_oct(n)
    elif op == 'bksp':
        return bksp(n)
    elif '->' in op:
        d = int(op.split('->')[1])
        x = int(op.split('->')[0])
        return replace(n, d, x)
    elif '/' in op:
        d = int(op.split('/')[1])
        return div_floor(n, d)
    elif '*' in op:
        d = int(op.split('*')[1])
        return mult(n, d)
       
results = set()
for n in numbers:
    for op_1 in all_items:
        for op_2 in all_items:
            if n == 0:
                for op_3 in all_items:
                    result = n
                    result = resolve_op(result, op_1)
                    result = resolve_op(result, op_2)
                    result = resolve_op(result, op_3)
                    print(f"{n} {op_1} {op_2} {op_3} = {result}")
                    results.add(result)
            else:
                result = n
                result = resolve_op(result, op_1)
                result = resolve_op(result, op_2)
                print(f"{n} {op_1} {op_2} = {result}")
                results.add(result)
print("Unique results: ", len(results))
print("Sorted Results: ", sorted(results))
print("Sum of unique results: ", sum(results))
