module riscv_core (
    input  wire        clk,
    input  wire        rst_n,
    output wire        halt,
    output wire [31:0] pc_out
);

    wire [31:0] pc, pc_next;
    wire [31:0] instr;
    wire [6:0]  opcode;
    wire [4:0]  rd, rs1, rs2;
    wire [2:0]  funct3;
    wire [6:0]  funct7;
    wire [31:0] imm;
    wire [31:0] rs1_data, rs2_data;
    wire [31:0] alu_result;
    wire        alu_zero;
    wire [31:0] mem_read_data;
    wire [31:0] write_back_data;
    wire [31:0] alu_operand_b;
    wire        branch_taken;

    wire        reg_write;
    wire        mem_read;
    wire        mem_write;
    wire        alu_src;
    wire        mem_to_reg;
    wire        branch;
    wire        jump;
    wire [3:0]  alu_op;
    wire [1:0]  pc_src;

    assign halt = (opcode == 7'b1110011);
    assign pc_out = pc;

    pc_register pc_reg (
        .clk(clk),
        .rst_n(rst_n),
        .pc_next(pc_next),
        .halt(halt),
        .pc(pc)
    );

    imem instruction_memory (
        .addr(pc),
        .instr(instr)
    );

    decoder dec (
        .instr(instr),
        .opcode(opcode),
        .rd(rd),
        .rs1(rs1),
        .rs2(rs2),
        .funct3(funct3),
        .funct7(funct7)
    );

    imm_gen imm_generator (
        .instr(instr),
        .opcode(opcode),
        .imm(imm)
    );

    control ctrl (
        .opcode(opcode),
        .funct3(funct3),
        .funct7(funct7),
        .reg_write(reg_write),
        .mem_read(mem_read),
        .mem_write(mem_write),
        .alu_src(alu_src),
        .mem_to_reg(mem_to_reg),
        .branch(branch),
        .jump(jump),
        .alu_op(alu_op),
        .pc_src(pc_src)
    );

    regfile register_file (
        .clk(clk),
        .rst_n(rst_n),
        .read_addr1(rs1),
        .read_addr2(rs2),
        .write_addr(rd),
        .write_data(write_back_data),
        .write_enable(reg_write),
        .read_data1(rs1_data),
        .read_data2(rs2_data)
    );

    assign alu_operand_b = alu_src ? imm : rs2_data;

    wire [31:0] alu_operand_a;
    assign alu_operand_a = (opcode == 7'b0010111) ? pc : rs1_data;

    alu arithmetic_logic_unit (
        .operand_a(alu_operand_a),
        .operand_b(alu_operand_b),
        .alu_op(alu_op),
        .result(alu_result),
        .zero(alu_zero)
    );

    branch_unit branch_eval (
        .funct3(funct3),
        .operand_a(rs1_data),
        .operand_b(rs2_data),
        .branch_taken(branch_taken)
    );

    dmem data_memory (
        .clk(clk),
        .addr(alu_result),
        .write_data(rs2_data),
        .mem_read(mem_read),
        .mem_write(mem_write),
        .funct3(funct3),
        .read_data(mem_read_data)
    );

    wire [31:0] pc_plus_4 = pc + 4;
    assign write_back_data = jump ? pc_plus_4 : (mem_to_reg ? mem_read_data : alu_result);

    pc_adder pc_calculator (
        .pc(pc),
        .imm(imm),
        .rs1_data(rs1_data),
        .pc_src(pc_src),
        .branch_taken(branch_taken),
        .jump(jump),
        .pc_next(pc_next)
    );

endmodule
