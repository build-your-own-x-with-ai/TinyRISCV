#!/bin/bash

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ASM_DIR="$SCRIPT_DIR/asm"
HEX_DIR="$SCRIPT_DIR/hex"
LINKER_SCRIPT="$SCRIPT_DIR/linker.ld"

mkdir -p "$HEX_DIR"

if [ ! -d "$ASM_DIR" ] || [ -z "$(ls -A "$ASM_DIR"/*.s 2>/dev/null)" ]; then
    echo "Error: No .s files found in $ASM_DIR"
    exit 1
fi

for asm_file in "$ASM_DIR"/*.s; do
    [ -e "$asm_file" ] || continue
    filename=$(basename "$asm_file" .s)
    echo "Compiling $filename..."

    riscv32-unknown-elf-as -march=rv32i -mabi=ilp32 -o "$HEX_DIR/$filename.o" "$asm_file"
    riscv32-unknown-elf-ld -m elf32lriscv -T "$LINKER_SCRIPT" -o "$HEX_DIR/$filename.elf" "$HEX_DIR/$filename.o"
    riscv32-unknown-elf-objcopy -O verilog "$HEX_DIR/$filename.elf" "$HEX_DIR/$filename.hex"

    echo "Generated $HEX_DIR/$filename.hex"
done

echo "All programs compiled successfully!"
