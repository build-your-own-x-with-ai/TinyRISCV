#!/bin/bash

cd "$(dirname "$0")"

echo "Running RISC-V Core Simulation..."
vvp riscv_core.vvp

if [ -f riscv_core.vcd ]; then
    echo "Simulation complete. VCD file generated."
    echo "To view waveforms, run: gtkwave riscv_core.vcd"
else
    echo "Error: VCD file not generated."
    exit 1
fi
