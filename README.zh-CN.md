# 有理考拉兹循环的一阶奇偶观测可以同时漏掉指定素数的完整幂次

**MoZiling8 · 研究预印本 · v1.0.0 · 2026 年 12 月 28 日**

[中文证明](paper/zh-CN.md) · [英文论文](paper/missed-primes.pdf) · [下载 PDF](https://github.com/MoZiling8/collatz-missed-primes/releases/download/v1.0.0/missed-primes.pdf) · [源文件](paper/missed-primes.tex) · [版本包](https://github.com/MoZiling8/collatz-missed-primes/releases/tag/v1.0.0) · [English](README.md)

即使提前指定的素数全部出现在循环分母里，而且每一个都达到要求的幂次，所有一阶读数仍然可能把这些素数全部漏掉。

## 两个结论

令 $`Q`$ 为各循环值的约分分母，$`Q_0`$ 为总和的约分分母，$`Q_1`$ 为总和与每个平移奇偶标签读数的最小公分母。任取有限非空的素数集，其中 $`p\ge5`$，给每个素数指定正整数下限 $`a_p`$。存在本原循环族，周期趋于无穷，奇偶字中 1 的个数保持不变，且同时满足

$$
v_p(Q)\ge a_p,\qquad v_p(Q_1)=0,\qquad Q_0\to\infty.
$$

对 5 另有精确控制指数的构造，周期、重量和约分因子均与 5 互素。对任一至少为 5 的素数，可在约分因子与它互素的条件下实现任意高的指数下限。

[已知的 465 位样本](https://github.com/Esythium/goldbach-proofs/blob/81383d9309ac41c5b3953143aacb23966b77c02f/research/proposals/collatz-round4/examples.md)漏掉一个因子 5。这里用 32,552 位字验证完整漏掉 25，又用 2,968,560 位字验证同一条圈同时漏掉 5 和 7。总和仍能检出别的因子。

本文没有解决一般的[一阶奇偶观测问题 FC6](https://github.com/Esythium/goldbach-proofs/blob/81383d9309ac41c5b3953143aacb23966b77c02f/research/proposals/collatz-round4/guides/integer-single-tag.md) 或考拉兹猜想。

## 如何核对

~~~sh
python -I -B -S -X utf8 checks/reproduce.py
~~~

[复算说明](REPRODUCE.md) · [证明导读](docs/review.md) · [引用格式](references.bib) · [校验清单](SHA256SUMS.txt) · [人机分工](docs/provenance.md)

MoZiling8 选择研究方向，提出问题，要求预先指定一组素数及其幂次下限，检查不同平移能否同时漏掉这些因子，并安排复核、查新与发布。OpenAI Codex（GPT-6）主要负责推导、构造、编程、计算、文献比对与中英文写作。内部审计由同一 AI 系统完成。未声明人工已独立核验并理解终稿证明的任何部分，尚无独立同行评议或形式化验证。
