def parse_input(lines):
    instructions = []

    for line in lines:
        line = line[6:].strip()

        if "if" in line:
            final_instruction = []

            line = line.split("if")

            if " - " in line[0]:
                line[0] = line[0].strip().split(" - ")
                final_instruction.append("SUB")
                final_instruction.append(line[0][0].strip())
                final_instruction.append(line[0][1].strip())
            else:
                line[0] = line[0].strip().split("+")
                final_instruction.append("ADD")
                final_instruction.append(line[0][0].strip())
                final_instruction.append(line[0][1].strip())

                
            if ">" in line[1]:
                line[1] = line[1].strip().split(">")
                final_instruction.append("GT")
                final_instruction.append(line[1][0].strip())
                final_instruction.append(line[1][1].strip())
            else:
                line[1] = line[1].strip().split("<")
                final_instruction.append("LT")
                final_instruction.append(line[1][0].strip())
                final_instruction.append(line[1][1].strip())

            instructions.append(tuple(final_instruction))

        else:
            if " - " in line:
                line = line.split(" - ")
                instructions.append(("SUB", line[0].strip(), line[1].strip()))
            else:
                line = line.split("+")
                instructions.append(("ADD", line[0].strip(), line[1].strip()))

    return instructions

instructions = []

with open('input.txt', 'r') as file:
    instructions = parse_input(file.readlines())

def execute_instruction(acc, instruction):
    if instruction[0] == "ADD":
        return acc + int(instruction[2])
    else:
        return int(instruction[1]) - acc

def reverse_instruction(acc, instruction):
    if instruction[0] == "ADD":
        return acc - int(instruction[2])
    else:
        return int(instruction[1]) - acc

possible_vals = {2026}

for i, instruction in enumerate(reversed(instructions)):
    print(i)

    if len(instruction) == 6:
        new_possible_vals = possible_vals.copy()
        
        # new_possible_vals = set()

        for acc in possible_vals:
            new_possible_vals.add(reverse_instruction(acc, instruction))

            # old_acc = reverse_instruction(acc, instruction)

            # if instruction[3] == "GT" and old_acc > int(instruction[-1]):
            #     new_possible_vals.add(old_acc)
            # elif instruction[3] == "GT" and acc <= int(instruction[-1]):
            #     new_possible_vals.add(acc)

            # if instruction[3] == "LT" and old_acc < int(instruction[-1]):
            #     new_possible_vals.add(old_acc)
            # elif instruction[3] == "LT" and acc >= int(instruction[-1]):
            #     new_possible_vals.add(acc)

        possible_vals = new_possible_vals
    else:
        new_possible_vals = set()

        for acc in possible_vals:
            new_possible_vals.add(reverse_instruction(acc, instruction))

        possible_vals = new_possible_vals

def execute_instructions(acc):
    for instruction in instructions:
        if len(instruction) == 6 and instruction[3] == "GT":
            if acc > int(instruction[-1]):
                acc = execute_instruction(acc, instruction)
            else:
                continue
        elif len(instruction) == 6 and instruction[3] == "LT":
            if acc < int(instruction[-1]):
                acc = execute_instruction(acc, instruction)
            else:
                continue
        else:
            acc = execute_instruction(acc, instruction)

    return acc

true_vals = set()

for val in possible_vals:
    if execute_instructions(val) == 2026:
        true_vals.add(val)

print(len(true_vals))