# QAOA fixed-angle critical depth 形式化核验

Lean 4.19.0 · 2027-01-02 · `analytic_interface`

核验一般单环稀释等价定理（`GeneralDilution`）、$d$-正则覆盖密度与不变量（`CoverLifting`）、三正则 $p=3$ 放电预算闭包与等号刻画（`DepthThreeClosure`）、$2^{55}$ 定点整数球算术与向下取整中点细分稳健性（`IntervalCert`）、$p=4$ 八环 $G_1$（288 顶点）与四层 $G_{34}^{(h)}$（$9,528h$ 顶点）一致性下界（`OctagonP4`）以及统一精确临界深度定理 $p_c = 4$（`CriticalDepth`）。

共 6 个模块、64 项内核声明。两轮离线独立编译及公理依赖检查通过，日志以 `AUDIT_DIFF_ZERO_OK` 结束。

下载 [lean-audit.zip](lean-audit.zip)，解压后运行 `python3 -B audit.py`。精确验证边界见压缩包内 `audit_report.md`。

压缩包 SHA-256 为 `012cbbfb751412e6722f828ca456740322eef85d44ff83ff1f7c110ad796c793`。
