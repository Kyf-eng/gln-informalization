# Write a proof with us · 一起写证明

**Start with [W01](W01.md) if you know linear algebra.** These are pieces of a future chapter on estimates for subspaces. Each page states a precise problem, gives the assumptions you may use and links to the original Lean argument. A mathematical comment in Chinese or English is enough to start.

**学过线性代数就能试 [W01](W01.md)。** 原作者已经在 Lean 里给出了证明。我们需要有人把其中一小段写成数学家能读、下一位合作者能接着写的文字。这里征集的是下一部分的初稿。现有 v0.2 的 [12 个复核问题](../review/README.md) 也继续开放。

| Task | What you can contribute / 可以交什么 | Threads / 讨论 |
|---|---|---|
| [W01 · Square-zero operator / 平方为零的算子](W01.md) | A dimension argument, then a proof with real ranks / 有限维证明或抽象秩版本 | [W01](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+W01+in%3Atitle) |
| [W02 · Sum of errors / 误差求和](W02.md) | A uniform bound using W01 as an input / 用 W01 的结论写一段不等式证明 | [W02](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+W02+in%3Atitle) |
| [W03 · Ultralimits / 超极限](W03.md) | A lemma on representatives, independent of W01–02 / 证明极限与代表元无关 | [W03](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+W03+in%3Atitle) |
| [W04 · The rank factor / 带秩因子的估计](W04.md) | Take a section or one of its three parts / 补写 W02 依赖的一节，可分三段合写 | [W04](https://github.com/Kyf-eng/gln-informalization/issues?q=is%3Aissue+W04+in%3Atitle) |

## How the pieces fit / 为什么要写这几段

One part of the source controls errors across a sequence of subspaces. W01 bounds an error for two adjacent terms by contributions from the endpoints. W02 combines this with a separate bound on each endpoint. W03 handles a different question in the same argument. Can we pass functions of pairs of subspaces to a limit without depending on our choices of representatives?

[W04](W04.md) supplies the endpoint estimate needed by W02. [The uniform bound in the source](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/FormsAsCovers/MainTheorem/PiecesTheorem/UltrapowerUniformity.lean#L84-L105) also needs other inputs. These are expository problems based on [the anonymous authors' Lean development](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451). The simplified formulations here are proposals for the exposition. Check their scope against the cited statements.

W01 把相邻两项之间的误差拆开，W02 用 W04 要证明的单点估计控制总误差。W03 处理同一段论证中传到极限的问题。这些稿件完成后，仍有其他输入要补。题面是我们为写作提取的版本，原始数学成果归上游匿名作者。

## Hand off one step / 怎么交稿

1. Check the linked threads. If one is active, reply there. Otherwise use **Start a thread** on the task page. Mention the part you want to try. An unfinished attempt leaves the question open for others.
2. Post the argument or the first obstacle. Name your assumptions, the source and what you checked yourself. Mention any substantial AI assistance. Partial proofs are welcome. No build, Git commands or model subscription is required.
3. A second reader can check the proof and its match to the source. Record corrections and any remaining inputs in the same thread. A draft can reach the paper once those checks are recorded, with a link to the contribution and the contributor's preferred credit. See [contribution and licensing details](../CONTRIBUTING.md).

先看有没有同题讨论。可以直接跟帖，或从题目页发起讨论。留下你证明的部分、用到的条件、还缺的一步、AI 协助情况和希望使用的署名。也可以接着别人的证明写，或独立检查它能否用于原文。认领不排他。未完成的稿件仍欢迎接力。

> W01 · 我先写有限维版。下面是我的推导……用到的条件是……我还没核对实值秩版本。希望下一位检查……我使用了……，亲自核对了……

[中文首页](../README.zh-CN.md) · [English home](../README.md) · [Suggest another piece](https://github.com/Kyf-eng/gln-informalization/issues/new?template=writing.md)
