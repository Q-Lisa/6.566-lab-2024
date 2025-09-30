.globl main
    .type main, @function

main:
    lea string(%rip), %rdi      # %rdi = &string
    mov $87, %rax               # SYS_unlink = 87
    syscall

    mov $60, %rax               # SYS_exit = 60
    xor %rdi, %rdi
    syscall

string:
    .ascii "/home/student/grades.txt\0"