# Fermionic formation · Lean 4.19.0 audit

**Lean 4.19.0 核验核心推导，物理实现接口待闭合**（`gap_flagged`）

已核验高斯方差与熵下界、允许复相位的种子精确平均、在显式实现接口下的秩端点与等价分类，以及热 Cooper 对的严格分离常数。实际 Majorana 种子约化谱、分级张量积传递与高斯正规形仍需实例化。

核验覆盖 36 个 Lean 模块、248 项源码声明和 569 项导出的内核声明。热 Cooper 对在 `0 < t < 1` 的严格分离下界为 `t²(1−t²)/(12(1+t²) ln 2)`。当 `t = 1/2` 时，每对为 `1/(80 ln 2)`。

[下载 Lean 审计包](lean-audit.zip) · [查看声明与校验和](MANIFEST.json)

解压后运行 `python3 -B audit.py`。脚本使用本机固定的 Lean 4.19.0 和预编译 Mathlib，参数为 `-j1 -DwarningAsError=true`。完整的已核验结论与接口见包内 `audit_report.md`，复编结果见 `audit.log`。

上游归档为 `open-problems-and-solutions:research/logs/research-decisions/2027-01/flagship-core-lean-20270101/fermionic-formation`。
