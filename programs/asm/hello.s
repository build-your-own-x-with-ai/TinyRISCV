.section .text
.globl _start

_start:
    li x1, 10
    li x2, 20
    add x3, x1, x2
    addi x4, x3, 5
    sub x5, x4, x1
    lui x6, 0x12345

    ecall
