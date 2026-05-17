module dmem (
    input  wire        clk,
    input  wire [31:0] addr,
    input  wire [31:0] write_data,
    input  wire        mem_read,
    input  wire        mem_write,
    input  wire [2:0]  funct3,
    output reg  [31:0] read_data
);

    reg [7:0] memory [0:4095];

    localparam FUNCT3_LB  = 3'b000;
    localparam FUNCT3_LH  = 3'b001;
    localparam FUNCT3_LW  = 3'b010;
    localparam FUNCT3_LBU = 3'b100;
    localparam FUNCT3_LHU = 3'b101;
    localparam FUNCT3_SB  = 3'b000;
    localparam FUNCT3_SH  = 3'b001;
    localparam FUNCT3_SW  = 3'b010;

    wire [11:0] byte_addr = addr[11:0];

    always @(posedge clk) begin
        if (mem_write) begin
            case (funct3)
                FUNCT3_SB: begin
                    memory[byte_addr] <= write_data[7:0];
                end
                FUNCT3_SH: begin
                    memory[byte_addr]     <= write_data[7:0];
                    memory[byte_addr + 1] <= write_data[15:8];
                end
                FUNCT3_SW: begin
                    memory[byte_addr]     <= write_data[7:0];
                    memory[byte_addr + 1] <= write_data[15:8];
                    memory[byte_addr + 2] <= write_data[23:16];
                    memory[byte_addr + 3] <= write_data[31:24];
                end
            endcase
        end
    end

    always @(*) begin
        if (mem_read) begin
            case (funct3)
                FUNCT3_LB: begin
                    read_data = {{24{memory[byte_addr][7]}}, memory[byte_addr]};
                end
                FUNCT3_LH: begin
                    read_data = {{16{memory[byte_addr + 1][7]}}, memory[byte_addr + 1], memory[byte_addr]};
                end
                FUNCT3_LW: begin
                    read_data = {memory[byte_addr + 3], memory[byte_addr + 2], memory[byte_addr + 1], memory[byte_addr]};
                end
                FUNCT3_LBU: begin
                    read_data = {24'b0, memory[byte_addr]};
                end
                FUNCT3_LHU: begin
                    read_data = {16'b0, memory[byte_addr + 1], memory[byte_addr]};
                end
                default: begin
                    read_data = 32'b0;
                end
            endcase
        end else begin
            read_data = 32'b0;
        end
    end

endmodule
