import os
import subprocess
import sys
import shutil

SRC_DIR = "src"
BUILD_DIR = "build"
OBJ_DIR = os.path.join(BUILD_DIR, "obj")
SYS_DIR = os.path.join(BUILD_DIR, "sys")
TARGET_BIN = os.path.join(BUILD_DIR, "test_kernel.bin")
LINKER_SCRIPT = "linker.ld"

def clean():
    if os.path.exists(BUILD_DIR):
        shutil.rmtree(BUILD_DIR)

def init_dirs():
    os.makedirs(OBJ_DIR, exist_ok=True)
    os.makedirs(SYS_DIR, exist_ok=True)

def build():
    init_dirs()

    boot_asm = os.path.join(SRC_DIR, "x86", "boot.asm")
    boot_obj = os.path.join(OBJ_DIR, "boot.o")
    kernel_c = os.path.join(SRC_DIR, "kernel", "kernel.c")
    kernel_obj = os.path.join(OBJ_DIR, "kernel.o")

    nasm_cmd = ["nasm", "-f", "elf32", boot_asm, "-o", boot_obj]
    if subprocess.call(nasm_cmd) != 0:
        sys.exit(1)

    gcc_cmd = [
        "gcc", "-m32", "-ffreestanding", "-nostdlib", 
        "-fno-builtin", "-fno-stack-protector", "-c", 
        kernel_c, "-o", kernel_obj
    ]
    if subprocess.call(gcc_cmd) != 0:
        sys.exit(1)

    ld_cmd = [
        "ld", "-m", "elf_i386", "-T", LINKER_SCRIPT, 
        boot_obj, kernel_obj, "-o", TARGET_BIN
    ]
    if subprocess.call(ld_cmd) != 0:
        sys.exit(1)

def run():
    if not os.path.exists(TARGET_BIN):
        build()

    qemu_cmd = ["qemu-system-i386", "-kernel", TARGET_BIN, "-nographic", "-smp", "2"]

    try:
        subprocess.run(qemu_cmd)
    except KeyboardInterrupt:
        print("\nExecution interrupted")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(1)

    command = sys.argv[1].lower()
    if command == "build":
        build()
    elif run(command == "run"):
        run()
    elif command == "clean":
        clean()
    else:
        print(f"Unknown command: {command}")