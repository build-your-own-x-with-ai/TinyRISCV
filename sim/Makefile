RTL_DIR = ../rtl
TB_DIR = ../tb
SIM_DIR = .

RTL_SOURCES = $(RTL_DIR)/core/*.v $(RTL_DIR)/datapath/*.v $(RTL_DIR)/memory/*.v $(RTL_DIR)/decoder/*.v
TB_SOURCES = $(TB_DIR)/*.v

IVERILOG = iverilog
VVP = vvp
GTKWAVE = gtkwave

all: compile

compile:
	@echo "Compiling Verilog sources..."
	$(IVERILOG) -o $(SIM_DIR)/riscv_core.vvp \
		-I $(RTL_DIR)/core -I $(RTL_DIR)/datapath -I $(RTL_DIR)/memory -I $(RTL_DIR)/decoder \
		$(RTL_SOURCES) $(TB_DIR)/riscv_core_tb.v

simulate: compile
	@echo "Running simulation..."
	$(VVP) riscv_core.vvp

wave: simulate
	@echo "Opening waveform viewer..."
	@open -a /opt/homebrew/Caskroom/gtkwave/3.3.107/gtkwave.app riscv_core.vcd || $(GTKWAVE) riscv_core.vcd wave.gtkw &

clean:
	rm -f $(SIM_DIR)/*.vvp $(SIM_DIR)/*.vcd
	rm -f ../programs/hex/*.o ../programs/hex/*.elf ../programs/hex/*.hex

.PHONY: all compile simulate wave clean
