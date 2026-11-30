// Stores the greater of R0 and R1 in R2

@R0
D=M
@R1
D=D-M
@FIRST
D;JGT
@R1
D=M
@OUTPUT
0;JMP

(FIRST)
@R0
D=M

(OUTPUT)
@R2
M=D

(END)
@END
0;JMP