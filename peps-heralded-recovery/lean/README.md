# PEPS 预告擦除恢复的 Lean 核验

核验局部 Gram 切断乘积下界、独立贯通概率等式、强制开放归纳、带权双侧算子比较和任意有限参考系统上的精确恢复。原始 Bell 接线到共同左因子和双侧停止树证据仍为显式条件。

- Lean 4.19.0，使用 `-j1 -DwarningAsError=true`。
- 21 个模块，167 项源码声明，包含生成项共核验 339 项内核声明。
- 两次离线重建的对象文件和审计日志逐字节一致，输出 `AUDIT_DIFF_ZERO_OK`。
- `lean-audit.zip` 的 SHA-256 为 `25294495f3ce4cae13de88aeb2a2e09021b91d89fb3454145d3fa65b3966c9bf`。

解压后执行 `python3 -B audit.py` 可重放。包内 `audit_report.md` 逐项列出原稿公式、Lean 入口和未决缺口。

上游归档 `open-problems-and-solutions:research/logs/research-decisions/2027-01/flagship-core-lean-20270101/peps-heralded-recovery`
