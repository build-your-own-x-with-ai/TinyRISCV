module imem (
    input  wire [31:0] addr,
    output wire [31:0] instr
);

    reg [31:0] memory [0:1023];

    initial begin
        $readmemh("program.hex", memory);
    end

    assign instr = memory[addr[11:2]];

endmodule
