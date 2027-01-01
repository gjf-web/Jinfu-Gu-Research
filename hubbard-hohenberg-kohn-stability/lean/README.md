# Hubbard Hohenberg–Kohn 稳定性 · Lean 核心证明

`lean-audit.zip` 包含 Lean 源码、离线复验脚本、逐项依赖审计、证明范围说明及文件校验和。`MANIFEST.json` 记录工具链、声明清单和交付文件的 SHA-256。

- 定理 1 从一致割权下界出发，经有符号层集恒等式、混合谱估计和电流界，证明均值零势上的 $cM^{-2}$ 响应下界。
- 定理 2 从局部占据态及带符号的跃迁矩阵计算三阶项，精确得到 $-7/360$ 和 $7/100$，并由显式尾项及连续性输入推出共同尺度上的异号和插值零点。
- 物理接口包括一致割权下界、响应的谱表示、电流交换子恒等式和局部双交换子上界，以及全格点带隙分支和余项估计。

解压后运行 `python3 -B audit.py`。脚本使用清单指定的本地 Lean 4.19.0 和预编译 Mathlib，成功时输出 `AUDIT_DIFF_ZERO_OK`。

归档引用 `open-problems-and-solutions:research/logs/research-decisions/2027-01/flagship-core-lean-20270101/hubbard-hohenberg-kohn-stability`。
