# Theorem 1 的 Lean 审计

归档覆盖论文的有理 `T_*`。Lean 4.19.0 核验了 6→5 Choi 矩阵的保迹、正性和 PPT、共轭反降解扩展的两个边缘、支撑秩、COS 矩阵反证，以及两种辅助信道的代数与速率预算。

`lean_grade` 为 `analytic_interface`。容量定理、稀有态的完整支撑与熵估计、84-use 输入的熵界，以及从 COS 完整矩条件到矩阵见证的推导，均在包内 `audit_report.md` 标明验证边界。

解压后使用指定的离线 Lean 和 Mathlib 运行 `python3 -B audit.py`。审计覆盖 16 个模块、637 个内核声明，成功标记为 `AUDIT_DIFF_ZERO_OK`。

归档引用 `open-problems-and-solutions:research/logs/research-decisions/2027-01/flagship-core-lean-20270101/zero-private-capacity-superactivation`

`lean-audit.zip` SHA-256 `a20698727f5733ecde63862db10894cb9802271f04aa3b8e3d25050279a94941`
