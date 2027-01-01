# Gaussian tomography 形式化核验

Lean 4.19.0 · 2027-01-01 · `analytic_interface`

核验固定有限副本数下的双模层析归约、相位递推、辛协方差、高斯重叠与测量误差界。连续 POVM 和量子态构造通过显式类型接口给出。 最坏情形成功率下确界结论对应论文定理 1 在双模、误差 1/32 和固定有限副本预算下的情形。

共 8 个模块、235 项声明（含 Lean 自动生成的声明）。两轮离线编译及公理依赖检查通过，日志以 `AUDIT_DIFF_ZERO_OK` 结束。

下载 [lean-audit.zip](lean-audit.zip)，解压后运行 `python3 -B audit.py`。精确的验证范围见压缩包内的 `audit_report.md`。

压缩包 SHA-256 为 `394a5237c797810180fc0890935ab98da96662b215c6323c0d633a04a69f8015`。

上游归档 `open-problems-and-solutions:research/logs/research-decisions/2027-01/flagship-core-lean-20270101/gaussian-tomography`。
