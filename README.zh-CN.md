# 一起把 Lean 里的大黎曼猜想证明写成数学论文

[从一道线性代数题开始](writing/W01.md) · [共写任务](writing/README.md) · [8 页短文](output/pdf/four-steps.pdf) · [258 页英文稿](output/pdf/GLn-v0.2.pdf) · [English](README.md)

一份给计算机检查的证明，怎样才能让数学家拿起纸笔就能读懂、找错、接着写？我们在读匿名作者的 [`constantterm/gln`](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451)，把其中的定义、论证和依赖重新组织成英文论文。欢迎用中文交一段证明，英文和排版可以后续一起整理。

## v0.3 候选稿（开放审查）

[18 页英文短文](output/pdf/GLn-v0.3-candidate.pdf) · [源码、范围与复现](paper/v03/README.md)。定理 6 研究从单侧零点数据恢复标量标准函数，定理 8 在明确输入下推导完备函数的零点线与极点重数。固定辅助素数的加强结论另有假设 9。保留 v0.2 正文及共写任务；此为 AI 协助的预发布候选稿，不是完整的大黎曼猜想证明，没有新增 Lean 形式化或人类同行评审。
## 第一次来，试试这一题

设 $d$ 是有限维向量空间上的线性算子，满足 $d^2=0$。给两个子空间 $A,B$，定义

$$
I_d(A,B)=\dim B-\dim A-2\bigl(\dim(dB+A)-\dim A\bigr).
$$

怎样证明 $I_d(A,B)\le I_d(0,A)+I_d(0,B)$？这里 $A,B$ 可以互不包含。

这道题是后面控制一串误差的第一步。读完 [W01 题面](writing/W01.md)，把推导贴到 [Issue #13](https://github.com/Kyf-eng/gln-informalization/issues/13)，另一位读者就能接着处理实值秩情形，或把这个估计用于 [W02](writing/W02.md)。熟悉超滤子的读者可以直接写 [W03](writing/W03.md)。

## 你可以怎么参加

- **写一段。** 看[共写任务](writing/README.md)，在对应的 Issue 下留言。可以发一条等式、一段证明或一个明确的卡点。无需安装 Lean，也无需通读整本书。
- **接一段。** 帮另一位贡献者找出隐含假设，把中文稿整理成英文 LaTeX，或沿着固定版本的 Lean 源码核对量词和适用范围。可提交小型 PR。
- **负责一节。** [W04](writing/W04.md) 需要解释 W02 中的误差为何随环境空间的秩一起变小，可以分三段合写。也可以从[源码索引](index/README.md)找到缺少的输入，在[新任务](https://github.com/Kyf-eng/gln-informalization/issues/new?template=writing.md)里贴出声明、前提和下游用途。
- **复核现稿。** 看[12 个复核问题](review/README.md)。比如[第 9 题](https://github.com/Kyf-eng/gln-informalization/issues/9)问，统一缩放后，两种表示能否同时满足原引理的系数约束？

请注明出处、实际核对过的步骤、尚未解决的问题和重要的 AI 协助。可以留下希望使用的署名。读者 [@itzikgolo](https://github.com/itzikgolo) 在 [#3](https://github.com/Kyf-eng/gln-informalization/issues/3) 和 [#4](https://github.com/Kyf-eng/gln-informalization/issues/4) 提出的两点意见，已经写进[第 5 章](paper/v02/feedback.tex)。两条原评论均注明使用了 ChatGPT。[贡献与署名说明](CONTRIBUTING.md)

## 现在能读到什么

[v0.2](https://github.com/Kyf-eng/gln-informalization/releases/tag/v0.2) 公开了 12 章英文工作稿和一篇独立短文。短文讨论一个局部正交性判据，在给定符号估计和除子表示的前提下，尝试把上游的 12 次极化改成 4 次。[证明与适用范围](review/four-steps.md)

长稿给出秩一的条件性零点判据，以及高秩情形下关于部分欧拉乘积的条件性推导。后者仍需链上的数值数据与非分歧处的 Ramanujan 界。完整大黎曼猜想、配对情形和 Sato–Tate 等内容尚未在本版重建完毕。[逐章范围](index/README.md)

原数学成果归上游匿名作者和相关贡献者。本项目使用 OpenAI Codex 辅助重建。新论证有待独立人工审查，尚未在此进行 Lean 形式化。[Andrew Sutherland 的验证资料](https://math.mit.edu/~drew/gln/)针对上游形式化工程，不能用来担保这份文字稿。

[构建说明](README.md#reproduce-the-checks-or-build-the-papers) · [Apache 2.0 许可证](LICENSE) · [来源与修改](NOTICE) · [引用信息](CITATION.cff)
