.section .text
.globl _start

_start:
    li x1, 5
    li x2, 1
    li x3, 0

factorial_loop:
    beq x1, x0, done
    mv x3, x2
    mv x4, x1

multiply_loop:
    beq x4, x0, multiply_done
    add x3, x3, x2
    addi x4, x4, -1
    j multiply_loop

multiply_done:
    mv x2, x3
    addi x1, x1, -1
    j factorial_loop

done:
    ecall
