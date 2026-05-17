`timescale 1ns / 1ps

module riscv_core_tb;

    reg clk;
    reg rst_n;
    wire halt;
    wire [31:0] pc_out;

    riscv_core uut (
        .clk(clk),
        .rst_n(rst_n),
        .halt(halt),
        .pc_out(pc_out)
    );

    initial begin
        clk = 0;
        forever #5 clk = ~clk;
    end

    initial begin
        $dumpfile("riscv_core.vcd");
        $dumpvars(0, riscv_core_tb);

        rst_n = 0;
        #20;
        rst_n = 1;

        #1000;

        if (halt) begin
            $display("Program halted at PC = 0x%h", pc_out);
        end else begin
            $display("Program did not halt within timeout");
        end

        $finish;
    end

    always @(posedge clk) begin
        if (rst_n) begin
            $display("PC = 0x%h, Instruction = 0x%h", pc_out, uut.instr);
        end
    end

endmodule
