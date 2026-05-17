module branch_unit (
    input  wire [2:0]  funct3,
    input  wire [31:0] operand_a,
    input  wire [31:0] operand_b,
    output reg         branch_taken
);

    localparam FUNCT3_BEQ  = 3'b000;
    localparam FUNCT3_BNE  = 3'b001;
    localparam FUNCT3_BLT  = 3'b100;
    localparam FUNCT3_BGE  = 3'b101;
    localparam FUNCT3_BLTU = 3'b110;
    localparam FUNCT3_BGEU = 3'b111;

    always @(*) begin
        case (funct3)
            FUNCT3_BEQ:  branch_taken = (operand_a == operand_b);
            FUNCT3_BNE:  branch_taken = (operand_a != operand_b);
            FUNCT3_BLT:  branch_taken = ($signed(operand_a) < $signed(operand_b));
            FUNCT3_BGE:  branch_taken = ($signed(operand_a) >= $signed(operand_b));
            FUNCT3_BLTU: branch_taken = (operand_a < operand_b);
            FUNCT3_BGEU: branch_taken = (operand_a >= operand_b);
            default:     branch_taken = 1'b0;
        endcase
    end

endmodule
