# Tiny RISC-V 处理器

一个用于教育目的的最小化 RISC-V 处理器 Verilog 实现，支持 RV32I 基础指令集和单周期架构。

## 截图

![RISCV_GCD](./Screenshots/RISCV_GCD.png)

## 特性

- **架构**: 单周期数据通路，哈佛架构
- **指令集**: RV32I 基础指令集（40 条指令）
- **内存**: 4KB 指令内存 + 4KB 数据内存
- **寄存器**: 32 个通用寄存器（x0 硬连线为零）

## 支持的指令

### 算术/逻辑运算 (10)
ADD, SUB, AND, OR, XOR, SLL, SRL, SRA, SLT, SLTU

### 立即数操作 (9)
ADDI, ANDI, ORI, XORI, SLLI, SRLI, SRAI, SLTI, SLTIU

### 加载/存储 (8)
LW, LH, LB, LHU, LBU, SW, SH, SB

### 分支 (6)
BEQ, BNE, BLT, BGE, BLTU, BGEU

### 跳转 (2)
JAL, JALR

### 高位立即数 (2)
LUI, AUIPC

### 系统 (1)
ECALL（用于停机）

## 前置要求

安装所需工具：

```bash
brew install icarus-verilog gtkwave 
brew install riscv64-elf-gcc
sudo ln -s /opt/homebrew/bin/riscv64-elf-as /opt/homebrew/bin/riscv32-unknown-elf-as
sudo ln -s /opt/homebrew/bin/riscv64-elf-ld /opt/homebrew/bin/riscv32-unknown-elf-ld
sudo ln -s /opt/homebrew/bin/riscv64-elf-gcc /opt/homebrew/bin/riscv32-unknown-elf-gcc
sudo ln -s /opt/homebrew/bin/riscv64-elf-objdump /opt/homebrew/bin/riscv32-unknown-elf-objdump
sudo ln -s /opt/homebrew/bin/riscv64-elf-objcopy /opt/homebrew/bin/riscv32-unknown-elf-objcopy
```

## 快速开始

1. **编译测试程序**:
```bash
cd programs
./compile.sh
cd ..
```

2. **复制程序到仿真目录**:
```bash
cp programs/hex/hello.hex sim/program.hex
```

3. **运行仿真**:
```bash
cd sim
make simulate
```

4. **查看执行轨迹**:
```bash
python3 ../tools/vcd_viewer.py riscv_core.vcd
```

预期输出：
```
================================================================================
程序停机于时间 255000
最终 PC: 0x00000060
执行指令总数: 24
================================================================================
```

5. **查看波形**（可选）:
   - **在线查看**: 上传 `sim/riscv_core.vcd` 到 https://vc.drom.io
   - **替代工具**: 使用 `cargo install surfer` 安装 Surfer
   - **GTKWave**: 在 Apple Silicon 上可能因 Rosetta 兼容性问题崩溃

## 项目结构

```
TinyRISCV/
├── rtl/                    # Verilog 源文件
│   ├── core/              # 核心模块（控制器、PC）
│   ├── datapath/          # 数据通路组件（ALU、寄存器堆）
│   ├── memory/            # 内存模块
│   └── decoder/           # 指令解码器
├── tb/                    # 测试平台
├── programs/              # 测试程序
│   ├── asm/              # 汇编源代码
│   └── hex/              # 编译后的十六进制文件
├── sim/                   # 仿真输出
├── docs/                  # 文档
└── tools/                 # 辅助工具
```

## 文档

- [架构说明](docs/architecture_zh.md) - 框图和数据通路
- [指令集参考](docs/instruction_set_zh.md) - 完整指令参考
- [内存映射](docs/memory_map_zh.md) - 地址空间布局
- [测试指南](docs/testing_guide_zh.md) - 如何测试和调试

## 测试程序

- `hello.s` - 基础算术运算
- `fibonacci.s` - 循环和分支
- `factorial.s` - 函数调用

## 从源码构建

```bash
cd sim
make compile
make simulate
```

## 许可证

MIT License

## 贡献

欢迎贡献！这是一个专注于清晰性和简洁性的教育项目。

---

[English Version](README.md)
