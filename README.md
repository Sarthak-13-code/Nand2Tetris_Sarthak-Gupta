
# Nand2Tetris Laboratory Work

Semester 3 implementations for the Nand2Tetris course at K.R. Mangalam University. This repository contains HDL chip implementations, Hack assembly programs, and a capstone project that progressively builds a complete computer from elementary logic gates.

## Repository Contents

| Directory | Work Covered |
| --- | --- |
| [Project-1](Project-1) | Boolean logic and elementary gates |
| [Project-2](Project-2) | Boolean arithmetic and 16-bit ALU |
| [Project-3](Project-3) | Sequential logic and memory |
| [Project-4](Project-4) | Hack CPU, memory and computer architecture |
| [Assembly/Basics](Assembly/Basics) | Addition, branching and looping |
| [Assembly/IO](Assembly/IO) | Keyboard, screen and instruction formats |
| [Capstone](Capstone) | Computer implementation, Python assembler and interactive graphics |

## Project 1 — Boolean Logic

Elementary logic gates implemented using Hardware Description Language (HDL):

- Basic gates: `And`, `Or`, `Not`, `Xor`
- 16-bit gates: `And16`, `Or16`, `Not16`
- Multi-way OR: `Or8Way`
- Multiplexers: `Mux`, `Mux16`, `Mux4Way16`, `Mux8Way16`
- Demultiplexers: `DMux`, `DMux4Way`, `DMux8Way`

## Project 2 — Boolean Arithmetic

Arithmetic chips and the Hack Arithmetic Logic Unit:

- `HalfAdder`
- `FullAdder`
- `Add16`
- `Inc16`
- `ALU`

The ALU performs arithmetic and logical operations and generates the `zr` (zero) and `ng` (negative) status flags.

## Project 3 — Sequential Logic and Memory

Implementation of sequential circuits and memory hierarchy:

- `Bit`
- `Register`
- `PC`
- `RAM8`
- `RAM64`
- `RAM512`
- `RAM4K`
- `RAM16K`

These components provide data storage, memory addressing and program counter functionality.

## Project 4 — Computer Architecture

Implementation of the major components of the Hack computer:

- [CPU.hdl](Project-4/CPU.hdl) — Decodes instructions, performs ALU operations, manages registers and controls program execution.
- [Memory.hdl](Project-4/Memory.hdl) — Integrates RAM, screen memory and keyboard memory.
- [Computer.hdl](Project-4/Computer.hdl) — Connects the CPU, ROM and memory to form a complete Hack computer.

## Assembly Programs

### Basics

- [Add.asm](Assembly/Basics/Add.asm) — Demonstrates arithmetic addition.
- [branching.asm](Assembly/Basics/branching.asm) — Demonstrates conditional branching and comparisons.
- [loop.asm](Assembly/Basics/loop.asm) — Demonstrates loops and repeated operations.

### Input and Output

- [keyboard.asm](Assembly/IO/keyboard.asm) — Demonstrates keyboard input.
- [screen.asm](Assembly/IO/screen.asm) — Demonstrates screen memory and pixel manipulation.
- [Hack-to-Binary.asm](Assembly/IO/Hack-to-Binary.asm) — Demonstrates Hack assembly instruction formats and binary representation.

## Capstone Project — Make the Computer Draw a Box

The [Capstone](Capstone) project combines computer architecture, assembly language and Python programming to demonstrate a working Hack computer system.

### Part A — Building the Computer

[View Part A](Capstone/PART-A)

Implementation and testing of:

- `CPU.hdl`
- `Memory.hdl`
- `Computer.hdl`

The components were tested using the official Nand2Tetris Hardware Simulator.

Tests performed:

- CPU Test
- CPU External Test
- Memory Test
- ComputerAdd Test
- ComputerMax Test
- ComputerRect Test

### Part B — Python Assembler

[View Part B](Capstone/PART-B)

A custom two-pass assembler developed using Python to convert Hack assembly programs into 16-bit machine language.

Features:

- Removal of comments and blank lines
- A-instruction and C-instruction translation
- Label and symbol resolution
- Automatic variable address allocation
- Generation of `.hack` machine-language files
- Duplicate-label detection and warning

#### Assembler Testing

| Program | Result |
| --- | --- |
| Add.asm | Comparison Successful |
| Max.asm | Comparison Successful |
| Rect.asm | Comparison Successful |
| Pong.asm | Comparison Successful |
| TestDuplicate.asm | Duplicate-label warning generated |

The duplicate-label warning feature was implemented according to the assigned personal number:

`K = 68`

`K mod 3 = 2`

### Part C — Interactive Box Program

[View Part C](Capstone/PART-C)

An interactive Hack assembly program that displays a black box on the screen whenever a keyboard key is pressed and removes it when the key is released.

#### Personalized Box Specifications

| Parameter | Value |
| --- | --- |
| Personal Number (K) | 68 |
| Starting Row | 68 |
| Ending Row | 87 |
| Height | 20 pixels |
| Width | 16 pixels |
| Starting Screen Address | 18560 |

The program was converted into machine language using the custom Python assembler developed in Part B and tested using the official CPU Emulator.

#### Key Pressed

![Box Key Pressed](Capstone/PART-C/Screenshot/Box_Key_Pressed.png)

#### Key Released

![Box Key Released](Capstone/PART-C/Screenshot/Box_Key_Released.png)

## Repository Structure

```text
Nand2Tetris_Sarthak-Gupta/
├── Project-1/
├── Project-2/
├── Project-3/
├── Project-4/
│   ├── CPU.hdl
│   ├── Memory.hdl
│   └── Computer.hdl
├── Assembly/
│   ├── Basics/
│   │   ├── Add.asm
│   │   ├── branching.asm
│   │   └── loop.asm
│   └── IO/
│       ├── Hack-to-Binary.asm
│       ├── keyboard.asm
│       └── screen.asm
├── Capstone/
│   ├── PART-A/
│   │   ├── CPU.hdl
│   │   ├── Memory.hdl
│   │   ├── Computer.hdl
│   │   └── screenshot/
│   ├── PART-B/
│   │   ├── assembler.py
│   │   ├── Add.asm
│   │   ├── Add.hack
│   │   ├── Max.asm
│   │   ├── Max.hack
│   │   ├── Rect.asm
│   │   ├── Rect.hack
│   │   ├── Pong.asm
│   │   ├── Pong.hack
│   │   ├── TestDuplicate.asm
│   │   ├── TestDuplicate.hack
│   │   └── Screenshot/
│   └── PART-C/
│       ├── Box.asm
│       ├── Box.hack
│       └── Screenshot/
└── README.md
```

## Running the HDL Projects

1. Open the official Nand2Tetris Hardware Simulator.
2. Load the required `.hdl` file.
3. Load the corresponding `.tst` test script.
4. Run the simulation.
5. Verify that the generated output matches the expected output.

[Hardware Simulator](https://nand2tetris.github.io/web-ide/chip/)

## Running Assembly Programs

1. Open the official Nand2Tetris Assembler.
2. Load the required `.asm` file.
3. Assemble the program to generate machine code.
4. Load the generated `.hack` file into the CPU Emulator.
5. Run the program and verify its output.

[Assembler](https://nand2tetris.github.io/web-ide/asm/)

[CPU Emulator](https://nand2tetris.github.io/web-ide/cpu/)

## Running the Custom Python Assembler

Navigate to the Part B directory:

```bash
cd Capstone/PART-B
```

Run the assembler:

```bash
python assembler.py Add.asm
```

To assemble the capstone box program:

```bash
python assembler.py ../PART-C/Box.asm
```

The generated `.hack` file can be executed using the Nand2Tetris CPU Emulator.

## Technologies and Tools

- Hardware Description Language (HDL)
- Hack Assembly Language
- Python
- Nand2Tetris Hardware Simulator
- Nand2Tetris CPU Emulator
- Nand2Tetris Assembler
- Visual Studio Code
- Git and GitHub

## Submission PDFs

- [Project 1 Lab Submission](Nand2Tetris_Lab1_Project1_Sarthak_Gupta.pdf)
- [Project 3 HDL Code and Screenshots](Nand2Tetris_Project3_HDL_Code_and_Screenshots_Updated.pdf)

## Author

**Sarthak Gupta**

- Course: B.Tech Computer Science and Engineering
- Semester: 3
- University: K.R. Mangalam University
- Subject: Nand2Tetris – I
- Personal Number (K): 68

