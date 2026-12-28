# Reproducing the computations

Extract the release ZIP or use a clean checkout of v1.0.0. From its top-level directory run

~~~sh
python -I -B -S -X utf8 checks/reproduce.py
~~~

Python 3.10 or later with assertions enabled is sufficient. The runner verifies the SHA-256 manifest and the complete file inventory, excluding Git metadata and the manifest itself. It starts each check separately and compares the output line by line with the stored transcript. No network or external packages are required. Recorded results used CPython 3.13.0.

[Main verification program](checks/verify.py) · [Expected output](checks/checks.txt) · [Manifest](SHA256SUMS.txt)

## What the program checks

1. All 3,899 eligible primitive binary rotation classes through length 15. Each rotation numerator and each tag is evaluated directly and compared with the weight formulas.
2. Simultaneous loss at 5 and 7 at length 2,968,560 and loss of 25 at length 421,200. In addition to the selector tests, the program starts with the bits in reverse order and reconstructs the first numerator modulo the square of the target divisor. It propagates the actual scaled numerators modulo that divisor and checks the total and all cyclic tag sums by columns. It does not factor the remaining denominator.
3. For the published length-465 control and the trace examples at lengths 624 and 32,552 it computes the exact reduction factor and the exact loss factors for the total and the single tags. The control comes from the [FC6 examples](https://github.com/Esythium/goldbach-proofs/blob/81383d9309ac41c5b3953143aacb23966b77c02f/research/proposals/collatz-round4/examples.md).
4. A length-312 control where only one of two powers of 5 disappears, an orientation reversal at length 624, trace checks for 7 and 13, and the base-five length lifts through modulus 5^17.

In the output, B is Q divided by the denominator of the total. M is Q divided by the least common denominator of the total and every single-tag reading.

## Rebuilding the paper

Copy [missed-primes.tex](paper/missed-primes.tex) to an empty directory outside this checkout as main.tex. The references are embedded. Run the following command three times to resolve the cross-references.

~~~sh
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex
~~~

The build used pdfTeX from TeX Live 2026 with SOURCE_DATE_EPOCH set to 1798416000 and FORCE_SOURCE_DATE set to 1. PDF bytes can differ on other installations.

## 中文说明

解压版本包，在顶层目录运行第一条命令。程序先检查文件清单，再启动独立进程复算，并逐行核对预期输出。请把 TeX 编译放在另一目录，避免生成的辅助文件改变清单。计算只检验有限样本，完整推导见[中文证明](paper/zh-CN.md)和[英文论文](paper/missed-primes.pdf)。
