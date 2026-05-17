module pc_adder (
    input  wire [31:0] pc,
    input  wire [31:0] imm,
    input  wire [31:0] rs1_data,
    input  wire [1:0]  pc_src,
    input  wire        branch_taken,
    input  wire        jump,
    output reg  [31:0] pc_next
);

    localparam PC_PLUS4  = 2'b00;
    localparam PC_BRANCH = 2'b01;
    localparam PC_JALR   = 2'b10;

    always @(*) begin
        case (pc_src)
            PC_PLUS4: begin
                pc_next = pc + 4;
            end
            PC_BRANCH: begin
                if (branch_taken || jump) begin
                    pc_next = pc + imm;
                end else begin
                    pc_next = pc + 4;
                end
            end
            PC_JALR: begin
                pc_next = (rs1_data + imm) & ~32'b1;
            end
            default: begin
                pc_next = pc + 4;
            end
        endcase
    end

endmodule
