# Lean 4 Verification Archive — `hamiltonian-learning`

- **Audit level**: Partial Lean 4.19.0 audit (main-text lemmas)（`原文局部`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `92` `.lean` source file(s) · `240` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Partial Lean 4.19.0 audit (92 module(s), 240 checked declarations) checks selected main-text lemmas while leaving remaining steps analytic. Exact scope and remaining gaps: 定理 2 逆界已在自适应测量树上独立证明。定理 3 已从局部强度推出双时长协议的误差、失败率与多项式查询时间上界。初始化在所有记录上与有理实现等价，已核行列式递推的整除、运算数及中间位长。整数调度、阈值取整及所有记录上的反馈、角度、切片数和容差已核。已核固定角度旋转综合、单及双比特门精确分解与反馈控制总门数。已核 Bell 制备、含相位的受控探针、两支概率和全记录已知门数界。从原始测量位到全部坐标的初始化、逐轮反馈估计、测量前旋转指令选择及累计布尔门数已核。Pell 表生成、带符号寻址、整树构造步数与多轮选择门数已核。经典位运算总成本待核。定理 1 已核式（1）局域截断、Bell 随机轴共享采样及联合误差界，缺引理 4、线性偏差、局域设计与多轮协议衔接。增补精确模型的时间和失败率已核。原稿引理 5 和增补有限精度实现未核。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：定理 2 逆界已在自适应测量树上独立证明。定理 3 已从局部强度推出双时长协议的误差、失败率与多项式查询时间上界。初始化在所有记录上与有理实现等价，已核行列式递推的整除、运算数及中间位长。整数调度、阈值取整及所有记录上的反馈、角度、切片数和容差已核。已核固定角度旋转综合、单及双比特门精确分解与反馈控制总门数。已核 Bell 制备、含相位的受控探针、两支概率和全记录已知门数界。从原始测量位到全部坐标的初始化、逐轮反馈估计、测量前旋转指令选择及累计布尔门数已核。Pell 表生成、带符号寻址、整树构造步数与多轮选择门数已核。经典位运算总成本待核。定理 1 已核式（1）局域截断、Bell 随机轴共享采样及联合误差界，缺引理 4、线性偏差、局域设计与多轮协议衔接。增补精确模型的时间和失败率已核。原稿引理 5 和增补有限精度实现未核。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `92` verified `.lean` source file(s) (`checks/AdaptiveCore.lean`, `checks/AmplifiedCore.lean`, `checks/BasisReadoutCore.lean`, `checks/BoxConverseCore.lean`, `checks/BoxCostCore.lean`, `checks/BoxEscapeCore.lean`, `checks/BoxGridCore.lean`, `checks/BoxInstrumentCore.lean`, ...)
