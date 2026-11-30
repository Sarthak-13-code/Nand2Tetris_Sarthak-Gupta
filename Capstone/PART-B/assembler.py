
import sys
import os

# Predefined symbols
symbols = {
    "SP": 0,
    "LCL": 1,
    "ARG": 2,
    "THIS": 3,
    "THAT": 4,
    "SCREEN": 16384,
    "KBD": 24576
}

for i in range(16):
    symbols["R" + str(i)] = i

# Destination table
dest = {
    "": "000",
    "M": "001",
    "D": "010",
    "MD": "011",
    "A": "100",
    "AM": "101",
    "AD": "110",
    "AMD": "111"
}

# Jump table
jump = {
    "": "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111"
}

# Computation table
comp = {
    "0": "0101010",
    "1": "0111111",
    "-1": "0111010",
    "D": "0001100",
    "A": "0110000",
    "M": "1110000",
    "!D": "0001101",
    "!A": "0110001",
    "!M": "1110001",
    "-D": "0001111",
    "-A": "0110011",
    "-M": "1110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "M+1": "1110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "M-1": "1110010",
    "D+A": "0000010",
    "D+M": "1000010",
    "D-A": "0010011",
    "D-M": "1010011",
    "A-D": "0000111",
    "M-D": "1000111",
    "D&A": "0000000",
    "D&M": "1000000",
    "D|A": "0010101",
    "D|M": "1010101"
}

# Read input file
if len(sys.argv) != 2:
    print("Usage: python assembler.py filename.asm")
    sys.exit(1)

filename = sys.argv[1]

with open(filename, "r") as file:
    lines = file.readlines()

# Remove comments and whitespace
instructions = []

for line in lines:
    line = line.split("//")[0]
    line = "".join(line.split())

    if line:
        instructions.append(line)

# PASS 1: Identify labels
rom_address = 0

for line in instructions:

    if line.startswith("(") and line.endswith(")"):

        label = line[1:-1]

        # Extra feature for K = 68
        if label in symbols:
            print("Warning: Duplicate label:", label)
        else:
            symbols[label] = rom_address

    else:
        rom_address += 1

# PASS 2: Generate machine code
ram_address = 16
machine_code = []

for line in instructions:

    # Skip labels
    if line.startswith("("):
        continue

    # A-instruction
    if line.startswith("@"):

        value = line[1:]

        if value.isdigit():
            address = int(value)

        else:
            if value not in symbols:
                symbols[value] = ram_address
                ram_address += 1

            address = symbols[value]

        if not 0 <= address <= 32767:
            raise ValueError("Invalid A-instruction: " + line)

        binary = format(address, "016b")
        machine_code.append(binary)

    # C-instruction
    else:

        destination = ""
        computation = line
        jump_value = ""

        if "=" in computation:
            destination, computation = computation.split("=")

        if ";" in computation:
            computation, jump_value = computation.split(";")

        binary = (
            "111"
            + comp[computation]
            + dest[destination]
            + jump[jump_value]
        )

        machine_code.append(binary)

# Generate .hack output file
output_file = os.path.splitext(filename)[0] + ".hack"

with open(output_file, "w") as file:
    for instruction in machine_code:
        file.write(instruction + "\n")

print("Assembly successful!")
print("Output file:", output_file)
print("Total instructions:", len(machine_code))
