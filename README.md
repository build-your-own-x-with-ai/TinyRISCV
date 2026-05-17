# Tiny RISC-V Processor

[中文版](README_zh.md) | English

A minimal educational RISC-V processor implementation in Verilog, supporting the RV32I base instruction set with a single-cycle architecture.

## Screenshots

![RISCV_GCD](./Screenshots/RISCV_GCD.png)

## Features

- **Architecture**: Single-cycle datapath with Harvard architecture
- **ISA**: RV32I base (40 instructions)
- **Memory**: 4KB instruction memory + 4KB data memory
- **Registers**: 32 general-purpose registers (x0 hardwired to zero)

## Supported Instructions

### Arithmetic/Logic (10)
ADD, SUB, AND, OR, XOR, SLL, SRL, SRA, SLT, SLTU

### Immediate Operations (9)
ADDI, ANDI, ORI, XORI, SLLI, SRLI, SRAI, SLTI, SLTIU

### Load/Store (8)
LW, LH, LB, LHU, LBU, SW, SH, SB

### Branch (6)
BEQ, BNE, BLT, BGE, BLTU, BGEU

### Jump (2)
JAL, JALR

### Upper Immediate (2)
LUI, AUIPC

### System (1)
ECALL (for halt)

## Prerequisites

Install the required tools:

```bash
brew install icarus-verilog gtkwave 
brew install riscv64-elf-gcc
sudo ln -s /opt/homebrew/bin/riscv64-elf-as /opt/homebrew/bin/riscv32-unknown-elf-as
sudo ln -s /opt/homebrew/bin/riscv64-elf-ld /opt/homebrew/bin/riscv32-unknown-elf-ld
sudo ln -s /opt/homebrew/bin/riscv64-elf-gcc /opt/homebrew/bin/riscv32-unknown-elf-gcc
sudo ln -s /opt/homebrew/bin/riscv64-elf-objdump /opt/homebrew/bin/riscv32-unknown-elf-objdump
sudo ln -s /opt/homebrew/bin/riscv64-elf-objcopy /opt/homebrew/bin/riscv32-unknown-elf-objcopy
```

## Quick Start

1. **Compile a test program**:
```bash
cd programs
./compile.sh
cd ..
```

2. **Copy program to simulation directory**:
```bash
cp programs/hex/hello.hex sim/program.hex
```

3. **Run simulation**:
```bash
cd sim
make simulate
```

4. **View execution trace**:
```bash
python3 ../tools/vcd_viewer.py riscv_core.vcd
```

Expected output:
```
================================================================================
PROGRAM HALTED at time 255000
Final PC: 0x00000060
Total instructions executed: 24
================================================================================
```

5. **View waveforms** (optional):
   - **Online**: Upload `sim/riscv_core.vcd` to https://vc.drom.io
   - **Alternative viewer**: Install Surfer with `cargo install surfer`
   - **GTKWave**: May crash on Apple Silicon due to Rosetta compatibility issues

## Project Structure

```
TinyRISCV/
├── rtl/                    # Verilog source files
│   ├── core/              # Core modules (control, PC)
│   ├── datapath/          # Datapath components (ALU, regfile)
│   ├── memory/            # Memory modules
│   └── decoder/           # Instruction decoder
├── tb/                    # Testbenches
├── programs/              # Test programs
│   ├── asm/              # Assembly source
│   └── hex/              # Compiled hex files
├── sim/                   # Simulation outputs
├── docs/                  # Documentation
└── tools/                 # Helper utilities
```

## Documentation

- [Architecture](docs/architecture.md) - Block diagrams and datapath
- [Instruction Set](docs/instruction_set.md) - Complete instruction reference
- [Memory Map](docs/memory_map.md) - Address space layout
- [Testing Guide](docs/testing_guide.md) - How to test and debug

## Test Programs

- `hello.s` - Basic arithmetic operations
- `fibonacci.s` - Loops and branches
- `factorial.s` - Function calls

## Building from Source

```bash
cd sim
make compile
make simulate
```

## License

MIT License

## Contributing

Contributions welcome! This is an educational project focused on clarity and simplicity.
