#!/bin/bash

VCD_FILE="riscv_core.vcd"

if [ ! -f "$VCD_FILE" ]; then
    echo "Error: $VCD_FILE not found. Run 'make simulate' first."
    exit 1
fi

echo "Opening GTKWave..."

if [ -d "/opt/homebrew/Caskroom/gtkwave" ]; then
    GTKWAVE_APP=$(find /opt/homebrew/Caskroom/gtkwave -name "gtkwave.app" | head -1)
    if [ -n "$GTKWAVE_APP" ]; then
        open -a "$GTKWAVE_APP" "$VCD_FILE"
        echo "GTKWave opened successfully"
        exit 0
    fi
fi

if command -v gtkwave &> /dev/null; then
    gtkwave "$VCD_FILE" wave.gtkw &
    echo "GTKWave opened successfully"
else
    echo "Error: GTKWave not found. Install with: brew install --cask gtkwave"
    exit 1
fi
