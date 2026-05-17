# 测试指南

## 运行仿真

### 快速测试

```bash
cd sim
make simulate
```

这会编译 Verilog 代码并使用当前的 `program.hex` 运行仿真。

### 查看执行轨迹

```bash
python3 ../tools/vcd_viewer.py riscv_core.vcd
```

输出显示：
- 时间戳
- 程序计数器（PC）值
- 执行的指令
- 停机状态
- 指令总数

### 测试不同程序

```bash
# 测试 hello.s（基础算术）
cp ../programs/hex/hello.hex program.hex
make simulate
python3 ../tools/vcd_viewer.py riscv_core.vcd

# 测试 fibonacci.s（循环和分支）
cp ../programs/hex/fibonacci.hex program.hex
make simulate
python3 ../tools/vcd_viewer.py riscv_core.vcd

# 测试 factorial.s（函数调用）
cp ../programs/hex/factorial.hex program.hex
make simulate
python3 ../tools/vcd_viewer.py riscv_core.vcd
```

## 查看波形

### 方案 1: Python VCD 查看器（推荐）

```bash
python3 ../tools/vcd_viewer.py riscv_core.vcd
```

显示带有 PC、指令和停机状态的执行轨迹。

### 方案 2: 在线查看器

1. 访问 https://vc.drom.io
2. 拖放 `sim/riscv_core.vcd` 文件
3. 在浏览器中浏览信号

### 方案 3: Surfer（基于 Rust）

```bash
# 安装
cargo install surfer

# 查看
surfer riscv_core.vcd
```

### 方案 4: GTKWave（不推荐在 Apple Silicon 上使用）

GTKWave 在 Apple Silicon Mac 上可能因 Rosetta 转换的字体渲染问题而崩溃。请使用上述替代方案。

## 编写测试程序

### 汇编模板

```assembly
.section .text
.globl _start

_start:
    # 你的代码
    li x1, 10        # 加载立即数
    li x2, 20
    add x3, x1, x2   # 加法
    
    ecall            # 停机（必需！）
```

### 编译

```bash
cd programs
./compile.sh
```

这会在 `programs/hex/` 中生成 `.hex` 文件。

### 支持的指令

完整列表见 [instruction_set_zh.md](instruction_set_zh.md)。

**要点：**
- 始终以 `ecall` 结束以停止处理器
- 仅使用 RV32I 基础指令（无 M 扩展）
- 内存地址：0x00000000-0x00000FFF（指令），0x10000000-0x10000FFF（数据）

## 调试

### 检查编译

```bash
# 查看反汇编
riscv32-unknown-elf-objdump -d programs/hex/hello.elf

# 查看十六进制文件
cat programs/hex/hello.hex
```

### 检查仿真输出

```bash
# 查看完整仿真日志
cat sim/riscv_core.vcd | grep "PC ="
```

### 常见问题

**程序不停机：**
- 缺少 `ecall` 指令
- 代码中有无限循环
- 分支目标错误

**意外行为：**
- 使用 objdump 检查指令编码
- 验证内存地址
- 检查寄存器使用（x0 始终为 0）

**编译错误：**
- 确保仅使用 RV32I（无乘除法）
- 检查 ABI：`-march=rv32i -mabi=ilp32`
- 验证链接器脚本路径

## 验证清单

- [ ] 程序编译无错误
- [ ] 在 `programs/hex/` 中生成十六进制文件
- [ ] 仿真运行无 Verilog 错误
- [ ] 程序停机（PC 停止递增）
- [ ] 预期的寄存器值（使用波形查看器检查）
- [ ] 内存操作正常工作（用于加载/存储测试）

## 性能分析

Python VCD 查看器显示：
- 执行的指令总数
- 执行时间（仿真时间单位）
- 最终 PC 值

详细时序分析，使用波形查看器检查：
- 每条指令的时钟周期（单周期应为 1）
- 控制信号时序
- 内存访问模式

## 高级测试

### 自定义测试程序

在 `programs/asm/` 中创建新的 `.s` 文件：

```bash
# 创建测试
cat > programs/asm/mytest.s << 'EOF'
.section .text
.globl _start
_start:
    # 你的测试代码
    ecall
EOF

# 编译
cd programs && ./compile.sh

# 运行
cd ../sim
cp ../programs/hex/mytest.hex program.hex
make simulate
```

### 指令覆盖率

要验证所有 40 条指令都能工作，创建一个综合测试来执行：
- 所有算术/逻辑运算
- 所有立即数操作
- 所有加载/存储变体（字节、半字、字）
- 所有分支条件
- 跳转指令（JAL、JALR）
- 高位立即数指令（LUI、AUIPC）

参见 `programs/asm/comprehensive.s`（待创建）作为示例。

## 故障排除

### GTKWave 崩溃

**问题：** GTKWave 在 Apple Silicon 上因 Rosetta 字体渲染问题崩溃。

**解决方案：**
1. 使用 Python VCD 查看器：`python3 ../tools/vcd_viewer.py riscv_core.vcd`
2. 使用在线查看器：https://vc.drom.io
3. 安装 Surfer：`cargo install surfer`

### 编译工具链问题

**问题：** 找不到 `riscv32-unknown-elf-*` 命令。

**解决方案：**
```bash
# 安装 RISC-V 工具链
brew install riscv64-elf-gcc

# 创建符号链接
sudo ln -s /opt/homebrew/bin/riscv64-elf-as /opt/homebrew/bin/riscv32-unknown-elf-as
sudo ln -s /opt/homebrew/bin/riscv64-elf-ld /opt/homebrew/bin/riscv32-unknown-elf-ld
sudo ln -s /opt/homebrew/bin/riscv64-elf-objcopy /opt/homebrew/bin/riscv32-unknown-elf-objcopy
```

### 仿真不运行

**问题：** `make simulate` 失败。

**解决方案：**
1. 检查是否安装了 Icarus Verilog：`which iverilog`
2. 确保在 `sim/` 目录中运行
3. 检查 `program.hex` 是否存在
4. 查看错误消息以获取具体问题

## 教育价值

此实现演示了：

1. **计算机体系结构基础**
   - 指令获取、解码、执行、内存、写回
   - 控制信号和数据通路
   - 内存层次结构

2. **数字设计**
   - Verilog HDL
   - 组合逻辑 vs 时序逻辑
   - 模块层次结构和接口

3. **RISC-V 指令集**
   - 指令格式（R、I、S、B、U、J）
   - 寄存器堆组织
   - 内存寻址

4. **验证**
   - 测试平台设计
   - 波形分析
   - 汇编编程
