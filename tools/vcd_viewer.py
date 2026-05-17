#!/usr/bin/env python3
"""
Simple VCD trace analyzer for Tiny RISC-V
Extracts key signals and displays execution trace
"""

import sys
import re

def parse_vcd(filename):
    """Parse VCD file and extract key signals"""
    signals = {}
    signal_map = {}
    current_time = 0
    traces = []

    with open(filename, 'r') as f:
        in_definitions = True

        for line in f:
            line = line.strip()

            # Parse variable definitions
            if line.startswith('$var'):
                parts = line.split()
                if len(parts) >= 5:
                    var_type, size, code, name = parts[1], parts[2], parts[3], parts[4]
                    signal_map[code] = name
                    signals[name] = {'size': size, 'code': code, 'values': []}

            # End of definitions
            elif line.startswith('$enddefinitions'):
                in_definitions = False

            # Time stamps
            elif line.startswith('#') and not in_definitions:
                current_time = int(line[1:])

            # Signal changes
            elif not in_definitions and line:
                if line[0] in '01xz':
                    # Single bit: 0code or 1code
                    value = line[0]
                    code = line[1:]
                    if code in signal_map:
                        name = signal_map[code]
                        signals[name]['values'].append((current_time, value))

                elif line[0] == 'b':
                    # Multi-bit: bVALUE code
                    parts = line.split()
                    if len(parts) == 2:
                        value = parts[0][1:]  # Remove 'b' prefix
                        code = parts[1]
                        if code in signal_map:
                            name = signal_map[code]
                            signals[name]['values'].append((current_time, value))

    return signals

def format_hex(binary_str, width=32):
    """Convert binary string to hex"""
    try:
        # Handle x and z values
        if 'x' in binary_str or 'z' in binary_str:
            return binary_str
        value = int(binary_str, 2)
        hex_width = (width + 3) // 4
        return f"0x{value:0{hex_width}x}"
    except:
        return binary_str

def analyze_execution(signals):
    """Analyze execution trace"""
    print("\n" + "="*80)
    print("TINY RISC-V EXECUTION TRACE")
    print("="*80)

    # Get PC and instruction changes
    pc_values = signals.get('pc_out', {}).get('values', [])
    instr_values = signals.get('instr', {}).get('values', [])
    halt_values = signals.get('halt', {}).get('values', [])

    # Create timeline
    timeline = {}
    for time, value in pc_values:
        if time not in timeline:
            timeline[time] = {}
        timeline[time]['pc'] = value

    for time, value in instr_values:
        if time not in timeline:
            timeline[time] = {}
        timeline[time]['instr'] = value

    for time, value in halt_values:
        if time not in timeline:
            timeline[time] = {}
        timeline[time]['halt'] = value

    # Print execution trace
    print(f"\n{'Time':<12} {'PC':<12} {'Instruction':<12} {'Halt':<6}")
    print("-"*80)

    prev_pc = None
    instruction_count = 0

    for time in sorted(timeline.keys()):
        entry = timeline[time]
        pc = entry.get('pc', '')
        instr = entry.get('instr', '')
        halt = entry.get('halt', '0')

        if pc and pc != prev_pc:
            pc_hex = format_hex(pc, 32)
            instr_hex = format_hex(instr, 32) if instr else ''
            halt_str = 'YES' if halt == '1' else 'NO'

            print(f"{time:<12} {pc_hex:<12} {instr_hex:<12} {halt_str:<6}")

            if halt == '1':
                print("\n" + "="*80)
                print(f"PROGRAM HALTED at time {time}")
                print(f"Final PC: {pc_hex}")
                print(f"Total instructions executed: {instruction_count}")
                print("="*80)
                break

            prev_pc = pc
            instruction_count += 1

    return instruction_count

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 vcd_viewer.py <vcd_file>")
        sys.exit(1)

    vcd_file = sys.argv[1]

    try:
        print(f"Parsing VCD file: {vcd_file}")
        signals = parse_vcd(vcd_file)

        print(f"\nFound {len(signals)} signals")

        # Analyze execution
        analyze_execution(signals)

        print("\nFor detailed waveform viewing, use:")
        print("  - Online: https://vc.drom.io (drag & drop VCD file)")
        print("  - Alternative: Install Surfer (Rust-based): cargo install surfer")

    except FileNotFoundError:
        print(f"Error: File '{vcd_file}' not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
