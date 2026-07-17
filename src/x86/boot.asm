bits 32

MODULEALIGN equ 1 << 0
MEMINFO     equ 1 << 1
FLAGS       equ MODULEALIGN | MEMINFO
MAGIC       equ 0x1BADB002
CHECKSUM    equ -(MAGIC + FLAGS)

section .multiboot
align 4
    dd MAGIC
    dd FLAGS
    dd CHECKSUM

section .text
global _start
global ap_bootstrap_start
global ap_bootstrap_end
extern bsp_main
extern ap_main

_start:
    cli
    mov esp, bsp_stack_top
.halt:
    hlt
    jmp .halt

align 4096
ap_bootstrap_start:
    bits 16
    cli
    xor ax, ax
    mov ds, ax
    db 0x66, 0xEA
    dd ap_entry_32
    dw 0x0B

bits 32
ap_entry_32:
    mov esp, ap_stack_top
    call ap_main
.halt:
    hlt
    jmp .halt
ap_bootstrap_end:

section .bss
align 16
bsp_stack_bottom:
    resb 16384
bsp_stack_top:

ap_stack_bottom:
    resb 16384
ap_stack_top: