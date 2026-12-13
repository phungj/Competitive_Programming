from itertools import product

commands = []

with open('input.txt', 'r') as file:
    line = file.readline()

    commands = line.split()

print(commands)

functions = dict()

def replace_factory(x, y):
    def replace(s: str):
        return s.replace(str(x), str(y))

    return replace

def multiply_factory(x):
    def multiply(s):
        s = int(s)
        s = x * s

        return str(s)

    return multiply

def append_factory(x):
    def append(s):
        return str(x) if s == "0" else s + str(x)

    return append

def octal_conv(s):
    s = int(s)
    return oct(s)[2:]

def backspace(s):
    if len(s) == 1:
        return "0"
    else:
        return s[:-1]

def divide_factory(x):
    def divide(s):
        s = int(s)
        s = s // x
        return str(s)

    return divide

functions['[1->9]'] = replace_factory(1, 9)
functions['[*6]'] = multiply_factory(6)
functions['[6]'] = append_factory(6)
functions['[*9]'] = multiply_factory(9)
functions['[oct]'] = octal_conv
functions['[3]'] = append_factory(3)
functions['[bksp]'] = backspace
functions['[0->9]'] = replace_factory(0, 9)
functions['[/2]'] = divide_factory(2)

total = 0
nums = {0}

for permutation in product(commands, repeat=3):
    display = "0"
    
    for command in permutation:
        display = functions[command](display)

        if int(display) not in nums:
            nums.add(int(display))

print(sum(nums))