# Testing Guide

## Running Simulations

### Quick Test

```bash
cd sim
make simulate
```

This compiles the Verilog and runs the simulation with the current `program.hex`.

### View Execution Trace

```bash
python3 ../tools/vcd_viewer.py riscv_core.vcd
```

Output shows:
- Time stamps
- Program counter (PC) values
- Instructions executed
- Halt status
- Total instruction count

### Testing Different Programs

```bash
# Test hello.s (basic arithmetic)
cp ../programs/hex/hello.hex program.hex
make simulate
python3 ../tools/vcd_viewer.py riscv_core.vcd

# Test fibonacci.s (loops and branches)
cp ../programs/hex/fibonacci.hex program.hex
make simulate
python3 ../tools/vcd_viewer.py riscv_core.vcd

# Test factorial.s (function calls)
cp ../programs/hex/factorial.hex program.hex
make simulate
python3 ../tools/vcd_viewer.py riscv_core.vcd
```

## Viewing Waveforms

### Option 1: Python VCD Viewer (Recommended)

```bash
python3 ../tools/vcd_viewer.py riscv_core.vcd
```

Shows execution trace with PC, instructions, and halt status.

### Option 2: Online Viewer

1. Go to https://vc.drom.io
2. Drag and drop `sim/riscv_core.vcd`
3. Navigate signals in the browser

### Option 3: Surfer (Rust-based)

```bash
# Install
cargo install surfer

# View
surfer riscv_core.vcd
```

### Option 4: GTKWave (Not Recommended on Apple Silicon)

GTKWave may crash on Apple Silicon Macs due to Rosetta translation issues with font rendering. Use alternatives above.

## Writing Test Programs

### Assembly Template

```assembly
.section .text
.globl _start

_start:
    # Your code here
    li x1, 10        # Load immediate
    li x2, 20
    add x3, x1, x2   # Add
    
    ecall            # Halt (required!)
```

### Compilation

```bash
cd programs
./compile.sh
```

This generates `.hex` files in `programs/hex/`.

### Supported Instructions

See [instruction_set.md](instruction_set.md) for complete list.

**Key points:**
- Always end with `ecall` to halt the processor
- Use only RV32I base instructions (no M extension)
- Memory addresses: 0x00000000-0x00000FFF (instruction), 0x10000000-0x10000FFF (data)

## Debugging

### Check Compilation

```bash
# View disassembly
riscv32-unknown-elf-objdump -d programs/hex/hello.elf

# View hex file
cat programs/hex/hello.hex
```

### Check Simulation Output

```bash
# View full simulation log
cat sim/riscv_core.vcd | grep "PC ="
```

### Common Issues

**Program doesn't halt:**
- Missing `ecall` instruction
- Infinite loop in code
- Branch target error

**Unexpected behavior:**
- Check instruction encoding with objdump
- Verify memory addresses
- Check register usage (x0 is always 0)

**Compilation errors:**
- Ensure using RV32I only (no multiply/divide)
- Check ABI: `-march=rv32i -mabi=ilp32`
- Verify linker script path

## Verification Checklist

- [ ] Program compiles without errors
- [ ] Hex file generated in `programs/hex/`
- [ ] Simulation runs without Verilog errors
- [ ] Program halts (PC stops incrementing)
- [ ] Expected register values (check with waveform viewer)
- [ ] Memory operations work correctly (for load/store tests)

## Performance Analysis

The Python VCD viewer shows:
- Total instructions executed
- Execution time (in simulation time units)
- Final PC value

For detailed timing analysis, use waveform viewers to inspect:
- Clock cycles per instruction (should be 1 for single-cycle)
- Control signal timing
- Memory access patterns

## Advanced Testing

### Custom Test Programs

Create new `.s` files in `programs/asm/`:

```bash
# Create test
cat > programs/asm/mytest.s << 'EOF'
.section .text
.globl _start
_start:
    # Your test code
    ecall
EOF

# Compile
cd programs && ./compile.sh

# Run
cd ../sim
cp ../programs/hex/mytest.hex program.hex
make simulate
```

### Instruction Coverage

To verify all 40 instructions work, create a comprehensive test that exercises:
- All arithmetic/logic operations
- All immediate operations
- All load/store variants (byte, half, word)
- All branch conditions
- Jump instructions (JAL, JALR)
- Upper immediate instructions (LUI, AUIPC)

See `programs/asm/comprehensive.s` (to be created) for an example.
