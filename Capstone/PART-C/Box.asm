// Capstone Project - Draw a Box
// Personal Number K = 68
// Starting row = 68
// Height = 20 rows
// Width = 16 pixels

(LOOP)

// Check keyboard input
@KBD
D=M
@BLACK
D;JNE

// No key pressed: white colour
@color
M=0
@DRAW
0;JMP

(BLACK)

// Key pressed: black colour
@color
M=-1

(DRAW)

// Starting screen address
// 16384 + (68 * 32) = 18560
@18560
D=A
@address
M=D

// Set height to 20 rows
@20
D=A
@rows
M=D

(DRAW_ROW)

// Draw or erase one screen word
@color
D=M
@address
A=M
M=D

// Move to the next screen row
@32
D=A
@address
M=D+M

// Decrease remaining rows
@rows
M=M-1
D=M

// Continue until 20 rows are completed
@DRAW_ROW
D;JGT

// Check keyboard again
@LOOP
0;JMP