# Minimal Bell scenarios separating quantum correlation sets

**Jinfu Gu · 2027 · Review preprint / 评阅预印本 · Showcase v2**  
`minimal-correlation-scenarios` · OQP N4 · `QSP-722d37ed006df8fb81b6e8c8`

## English

Start with [paper.pdf](paper.pdf) (35 pages). **This edition supersedes the initial 23-page edition** by integrating the R3/R4 separations in `(2,2;3,4)` and `(2,3;5,2)`. Both are unconditional: the constructed sequences of finite-dimensional tables have cluster points, and every such cluster point belongs to `C_qa` but not `C_qs`. The [internal audit report](audit_report.md) records the proof checks, corrections, verifier output and PDF tests in Chinese.

Pages 1–6 give the results, size comparison (p. 4), limitations and references. Appendices A–G retain the earlier proofs. For the new results go to **H** (p. 25, flag construction and dimension bound), **I** (p. 29, collapse on a specified mirror face) and **J** (p. 31, merger obstructions; the dimension-24 certificate is on p. 35).

### What the size bounds mean

A scenario `(m_A,m_B;o_A,o_B)` lists question counts first, then answer counts; `(m,o)` alone abbreviates the symmetric `(m,m;o,o)`. In `BB`, `TT` and `TB`, the letters refer to one party each: `B` has three binary questions and `T` two ternary questions. The models are finite-dimensional tensor (`C_q`), spatial tensor with vector or normal state (`C_qs`), the Euclidean closure of finite-dimensional tables (`C_qa`) and commuting (`C_qc`). The first two inclusions are Line 1; the last is Line 2.

`S = m_A o_A + m_B o_B` counts local question–answer pairs, `N = (m_A o_A)(m_B o_B)` counts all cells including padding, and `H = m_A + m_B + o_A + o_B` sums the alphabet sizes.

| Comparison | S | N | H | Status |
|---|---:|---:|---:|---|
| `C_q` vs `C_qs` | 12 | 36 | 10 | Exact minima, attained by both `BB` and `TT` |
| `C_q` vs `C_qa` | 12 | 36 | 10 | Exact minima, same witnesses |
| `C_qs` vs `C_qa` | 14 | 48 | 11 | Proved upper bounds via `(2,2;3,4)`, not proved minimal |

For `C_q` vs `C_qs` and `C_q` vs `C_qa`, the exact minima are **`12/36/10`**. For `C_qs` vs `C_qa`, **`14/48/11` gives proved upper bounds, not proved minima**.

- **Two questions each (`m_A = m_B = 2`):** `(2,2;4,4)` → `(2,2;3,4)` lowers the bounds **`16/64/12 → 14/48/11`**. Only `TT` remains undecided in this slice, up to exchange.
- **Unrestricted inputs:** `(3,3;3,2)` already gave `15/54/11`. The global proved upper bounds improve **`15/54/11 → 14/48/11`**; `H` is unchanged. The new `(2,3;5,2)` witness has `16/60/12` and uses three binary questions on Bob's side.

**OPEN dichotomy:** after excluding one question, one answer and the two-binary-question collapse, any party other than `T` or `B` has `mo ≥ 8` and `m+o ≥ 6`. If at least one of `BB, TT, TB` admits a `C_qa` table outside `C_qs`, the exact minima are `12/36/10`; otherwise they are `14/48/11`. The specified-face results do not decide this.

### Results and limits

- **Theorems 1–2.** With at most two questions on one side and at most two answers to each, all four models coincide, without a trace hypothesis. Four rational tables in `BB=(3,3;2,2)`, `TT=(2,2;3,3)`, `TB_4=(2,4;3,2)` and `T_4B=(2,3;4,2)` are spatial but not finite. The symmetric minima are `(3,2)` and `(2,3)`. The binary separation via the I3322 inequality is credited to Pauwels and Douglas. `TB=(2,3;3,2)` on Line 1 is **OPEN** here; the two asymmetric examples are not asserted to be minimal.
- **Theorem 3.** In `(3,3;3,2)`, `(2,3;7,2)` and `(2,2;4,4)` the limits have explicit algebraic recipes. In `(2,2;3,4)` and `(2,3;5,2)`, Lemma C1 gives finite solutions at every stage. Proposition C2 excludes every spatial realization of **any cluster point**. Neither traciality nor a unique limit is assumed. Inequality (13) gives a lower bound on the smaller of the two original local dimensions of a finite approximation. In each of the five scenarios and in symmetric `(3,3)`, two different tables witness `C_q ⊊ C_qs ⊊ C_qa`.
- **Theorem C3.** For three arms with at most three levels each, complete mirror agreement and the fixed scalar-sum equality force `C_qc` tables to be finite on the specified face. No extra questions or free refinements are allowed. This is not a global equality for `TT` or `TB`.
- **Theorems A1–A2 and Example B.** On the coarse agreement and test-1 face, either specified zero cell suffices for local POVM dimension at most 111. A separate argument handles a fixed spatial family of coherent neighboring-cell mergers with moving complex bases. An example with full Schmidt support, nontracial local states and both local families irreducible still admits a different realization in dimension 24 per side. No optimality is claimed for 24.
- **Theorem 4 — CONDITIONAL.** The two-list encoding and decoding results are unconditional. In particular, any sequence of finite strategies approaching the encoded table decodes to finite strategies approaching the source table. Assuming `MIP* = RE` supplies a `C_qc` table outside `C_qa` in some finite scenario, the minimum input count with unrestricted outputs is two per party. For a symmetric source with `m ≥ 3`, use `d = ceil(m/2)` and `k = d·o`. The least output count and small-output Line 2, including symmetric `(2,3)`, `(3,2)` and `(3,3)`, remain **OPEN** here.

### Reproduce offline

[SHA256SUMS](SHA256SUMS) covers six files: [audit_report.md](audit_report.md), [main.tex](main.tex), [paper.pdf](paper.pdf), [citation.bib](citation.bib), this README and [verify_paper.py](verify_paper.py). Check the distributed files **before** rebuilding. The six references are typeset inline; the unchanged bibliography provides those six records and one uncited preprint record. No BibTeX pass, external audit files, external solver or network access is needed.

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1 NUMEXPR_MAX_THREADS=1 VECLIB_MAXIMUM_THREADS=1
sha256sum -c SHA256SUMS
python3 -B verify_paper.py
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -jobname=paper main.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -jobname=paper main.tex
```

`shasum -a 256 -c SHA256SUMS` is an alternative checksum command. Use Python 3.10+ with assertions enabled, **not** `-O`. The verifier needs only its own file, `main.tex` and the standard library. It is single-threaded and uses integers, `Fraction`, polynomial and quotient-ring arithmetic, and rational interval bounds, without floating point or sampling. The audit report gives the timed run on Python 3.13.7. Success is exit 0 with `PASS` on the last line.

The build used pdfLaTeX from TeX Live 2025, including NewTX, microtype, hyperref and bookmark. The first pass populates references and citations. Inspect `paper.log` after the second pass: the distributed build had no errors, warnings, unresolved references/citations or overfull boxes, and no unresolved placeholders in the extracted PDF text. Dates and the PDF trailer ID are suppressed. Byte-identical rebuilding depends on the same engine, packages and fonts.

### What the verifier establishes

- It parses **14 marked arrays** directly from `main.tex`, checking every cell (342 fields including row labels, excluding column headers). The original seven include four probability tables, the corner laws, steering coefficients and label overlaps. It recomputes **all 168 probabilities** from infinite geometric ray sums, checks truncations of lengths 1–6, dilation, printed moments, rank readouts, marginal-preserving perturbations and restricted deletions. It checks the citation keys, IDs and cross-references.
- It checks both projection recursions, small Gram-kernel examples, 64 steps of pair moments, the rank-only counterexample, the integer certificate through step 1024 and tail constants. It reconstructs all **54, 84 and 64** entries of the three algebraic limits. Both encodings are tested for dimensions 2–10, including the derivative constraint and examples where fine projections leave the coarse cyclic space or state and dimension weights differ.
- The seven new arrays are the size comparison, arm parameters, two-block test labels, six weighted rays, two repair matrices and six third-question cells. It checks the order of the sample labels, derives the weighted rays from the original `TB_4` geometry and checks the transcription of all 41 displays in H–J. Tests include 740 small flag profiles, 62 pivot sets, 45 complex rank-two cuts, the two triangle slopes and a noncommuting matrix reflection from order four to order two.
- The **48 and 60** cells checked in H are finite readout tests in dimension four, **not** the shifted-rank approximants or their cluster points. In J the verifier checks the conditional transfers, complex crossing maps, two positive-contraction tests, geometric tail repair and all **36** entries of Example B against a direct 24-dimensional construction.

These finite checks complement the proofs of convergence, existence, rigidity, factor reduction and exclusion of arbitrary strategies. They do not establish infinite-dimensional assertions by enumeration. AI assistance in drafting, argument checking and code preparation is disclosed in the paper. There is no Lean 4 formalization. Bibliographic data were retained from the supplied offline records; external priority was not assessed.

## 中文

本版为 **v2 展示版**，整合 R3 提出、R4 内部审计通过的 `(2,2;3,4)` 与 `(2,3;5,2)` 两个分离，取代最初的 23 页版本。[论文](paper.pdf) 共 35 页，第 4 页对照规模指标，第 6 页列出未决问题和参考文献。附录 A–G 保留前版证明；H（第 25 页起）证明不等秩旗标的存在、聚点分离和逼近维数下界，I（第 29 页起）证明三谱镜像面上的有限化，J（第 31 页起）分析合并障碍，第 35 页给出每侧 24 维的独立证书。证明核查、修订、程序输出及 PDF 复验见[中文内部审计报告](audit_report.md)。

四元组依次为双方问题数、双方答案数。`S` 计两侧问题–答案对数之和，`N` 计整张矩形表的单元格数（含补位），`H` 计四个字母表大小之和。`C_q`、`C_qs`、`C_qa`、`C_qc` 依次指有限维张量模型、空间张量模型、有限维表的欧氏闭包和异方交换模型。前两个包含关系合称第一条线，最后一个为第二条线。

- **已证。** `C_q` 对 `C_qs` 以及 `C_q` 对 `C_qa` 的三项最小值均为 **`12/36/10`**，`BB`、`TT` 都可达到。`TB=(2,3;3,2)` 在第一条线上仍为**开放问题**。
- **仅为上界。** `C_qs` 对 `C_qa`，限双方各两问（`m_A = m_B = 2`）时，`(2,2;4,4)` → `(2,2;3,4)` 使上界从 `16/64/12` 降到 `14/48/11`。不限制输入时，`(3,3;3,2)` 已给出 `15/54/11`，全局已证上界因此是 **`15/54/11 → 14/48/11`**，其中 `H` 未降低。尚未证明这三个上界最小。另一新例 `(2,3;5,2)` 为 `16/60/12`。若 `BB, TT, TB` 中至少一个存在此类分离，最小值为 `12/36/10`，否则为 `14/48/11`。这一二择尚未解决。
- **适用范围。** 两个新分离对任一聚点均成立，不预设唯一极限或空间态的迹性。C3 只涉及指定镜像标量和面；A1 需要粗等号与指定零格，A2 固定空间态、Alice 两问及 Bob 前两问，第三问按指定相邻单元分块。例 B 的两侧局部测量均无限维不可约、局部态非迹，但同一表另有每侧 24 维的 POVM 实现。
- **定理 4 为条件性结论。** 编码与近似解码本身无条件。假定 `MIP* = RE` 提供某个有限场景的 `C_qc` 与 `C_qa` 分离，才得到不限输出时每侧最少两问。最少输出及第二条线的小输出问题仍未解决。

在本目录按上方命令先校验六个文件的 SHA-256，再运行复算程序和两遍 pdfLaTeX。程序直接解析 `main.tex` 中 14 个数组，逐格检查 342 个字段（含行标签，不含列头），重算原有 168 个概率，检查代数极限、规模、旗标、谱截层、三角闭路、射线及 24 维证书。48 格和 60 格的四维小样只检验读表，不是无理极限表。程序只用标准库和精确算术，不得用 `-O`；成功时退出码为 0，末行为 `PASS`。有限复核不替代对一般实现的数学证明。论文披露了 AI 辅助写作、论证检查与代码准备；未经 Lean 4 形式化，未作首创性认定。

This review preprint has not been externally peer reviewed.
