# 人工智能系统 · 期末模拟卷

**B 卷**　[试题册](mock-final-b.pdf)　·　[参考答案与评分细则](mock-final-b-solutions.pdf)　·　[考点与组卷说明](B.md)

## A 卷

**[试题册](mock-final.pdf)**　·　[参考答案与评分细则](mock-final-solutions.pdf)　·　[按 Lecture 回看妙记与 PPT](../FINAL_REVIEW.md)

按 A4 原尺寸打印试题册。建议单选用 8 分钟，填空用 12 分钟，计算与简答用 90 分钟，最后 10 分钟检查单位、方向和边界。两册的同一页对应同一组题。

## 命题依据

[第一次小测](https://github.com/8august8/sii-course/blob/main/courses/ai-systems/quizzes/02-04-classroom-quiz-with-solutions.pdf) 和 [第二次小测](https://github.com/8august8/sii-course/blob/main/courses/ai-systems/quizzes/06-12-classroom-quiz-with-solutions.pdf) 各 11 题、50 分。沿用小测的单选、填空和分步计算，保留手算规模，增加解释原因、画图和比较方案的分值。

第 13 次课 00:02:19、00:03:16 谈到闭卷、笔算和题量。第 14 次课 00:48:04、00:49:49 谈到时长和题型，00:50:50 说明 FlashAttention 的复习深度。本卷据此自拟 22 题、100 分。各题分值及下表中的组合方式由编者设计，正式考试以课程通知为准。

## 做完后按题回看

下表区分课堂点名的要求与模拟卷扩展的问法。妙记编号对应上课次数，原课件 Lecture 编号及页码见答案册每题末尾。

| 题号 | 复习内容 | 妙记定位 |
| --- | --- | --- |
| 01–04 | 小测式辨析，练习梯度方向、分片、warp 分工和路由计数 | 课堂延伸 |
| 05–07 | 融合读写、转置步幅、KV 读取量 | 07 · 01:07:54，03 · 01:00:29，08 · 01:19:39 |
| 08–10 | 块分配与共享、量化开销、张量并行 | 09 · 01:24:35，13 · 00:17:47，11 · 01:14:10 |
| 11–12 | 计算图求导、**CPU 缓存命中与淘汰** | 02 · 00:36:37，12 · 01:31:16 |
| 13–14 | **CUDA 启动参数**、地址和分块代价 | 05 · 00:08:25，04 · 02:04:29，03 · 01:48:43 |
| 15–16 | 缓冲约束、**自注意力公式**、两种掩码 | 07 · 00:07:51，08 · 00:08:41，14 · 00:46:09 |
| 17–18 | 片上容量与版本、**集合通信结果**、广播 | 14 · 00:50:50，10 · 00:06:59、00:12:42 |
| 19–20 | **通信时间与发送量、DDP 和 ZeRO 状态** | 13 · 00:49:21，10 · 01:27:25 |
| 21–22 | 两种训练流水线、连续批处理、**TTFT 和 TPOT** | 11 · 00:32:01，13 · 00:53:44，12 · 00:21:16 |

粗体标出课堂肯定点名的知识点。具体题面、数值及延伸问法不代表老师承诺出题。例如第 08 题在按块分配的基础上增加了前缀共享条件。

## 重新排版

在本目录使用含 ctex、Fandol 和 TikZ 的 XeLaTeX。各编译两遍以生成书签。若改变分页，请同步检查页脚总页数和两册题号。

```sh
xelatex -jobname=mock-final questions.tex
xelatex -jobname=mock-final questions.tex
xelatex -jobname=mock-final-solutions answers.tex
xelatex -jobname=mock-final-solutions answers.tex
```
