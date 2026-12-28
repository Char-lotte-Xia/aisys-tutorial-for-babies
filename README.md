# 人工智能系统 · 零基础逐页精读

**[在线阅读 01–14 讲](https://char-lotte-xia.github.io/aisys-tutorial-for-babies/)**　·　[查看部署进度](https://github.com/Char-lotte-Xia/aisys-tutorial-for-babies/actions/workflows/pages.yml)

跟着上海创智学院 Siyuan Feng 的 [System for Artificial Intelligence 2026 课程](https://syfeng.net/pages/teaching.html) 学习。第 01–14 讲共 **950 页讲解、950 道自测**。在线版每页直接显示对应课件图，点击图片可以放大。下方是中文拆解和可展开的自测题。

**[下载 14 讲精读包](https://github.com/Char-lotte-Xia/aisys-tutorial-for-babies/raw/refs/heads/main/dist/人工智能系统01-14精读.zip)**

解压后用浏览器打开 `index.html`，可以跨讲搜索、按小节跳转。网页里的绿色自测框可展开答案。PDF 适合做批注，每页都有对应原课件的链接。仓库中的轻量下载包只含讲解、自测与原课件链接，带图离线版可按下方步骤生成。部分浏览器会忽略 PDF 页码链接，此时按讲义右上角的页码定位。

## 期末模拟卷

**B 卷 · 进阶**　[下载试题册 PDF](exams/mock-final-b.pdf)　·　[下载独立答案册 PDF](exams/mock-final-b-solutions.pdf)　·　[查看 B 卷考点](exams/B.md)

**A 卷 · 基础**　**[下载试题册 PDF](exams/mock-final.pdf)**　·　[下载独立答案册 PDF](exams/mock-final-solutions.pdf)　·　[命题依据与考点索引](exams/README.md)

建议闭卷限时 120 分钟。全卷 100 分，4 道单选、6 道填空、12 道计算与简答。两册各 8 页，按页对应。答案含步骤、给分点和原 PPT 页码。题目参照两次小测和课堂答疑自拟。

## 期末复习讲义

**[在线复习与分步解法](https://char-lotte-xia.github.io/aisys-tutorial-for-babies/final-review.html)**　·　[在 GitHub 直接阅读](FINAL_REVIEW.md)

按 Lecture 01–14 对照 PPT 页码与妙记时间戳。可筛选会考、可能考和不考，另列小测练习与资料缺口。26 道例题附推导、单位和验算。网页可折叠解法，打印时自动展开。Lecture 14 暂无授课转写。

## 按课堂提示复习

[按 14 次上课顺序浏览](https://char-lotte-xia.github.io/aisys-tutorial-for-babies/#replays) · [查看批注源稿](notes/classroom.txt)

从 9 月 17 日到 12 月 24 日的飞书妙记中整理出 **171 条带时间的笔记，分布在 157 页课件上**。在首页展开一次课，点击主题即可跳到对应 PPT 页并展开讲解。也可以在全册搜索「考试提示」「范围提醒」或「第1次课」。PDF 直接显示补充内容。

- **40 条考试提示、14 条范围提醒**区分小测讲评、老师设想的题型和后来补充的范围。提到可能出题不等于确定会考，考试安排以课程最新通知为准。
- **课堂重点、讲解与问答**按课堂思路重述。部分例子为便于手算重新设数，自动转写中的术语按课件校正，未逐句核听音频。
- **时间戳**从每次合并回放开头起算，标记相关发言段的起点。第一讲有一段重复录音，重复内容合并整理。早期黄色批注保留了部分简短算例，蓝色和橙色标题可展开详细讲解。
- **上课次序和课件编号不同**。例如第 4、5 次课都涉及 CUDA，第 14 次课的树形验证对应课件 13 P45。课件 14 是强化学习后训练，当前 14 次回放未覆盖，保留原讲解和自测。

| 想复习的问题 | 直接跳转 |
| --- | --- |
| 为什么参数从 1 更新成 1.8 后，损失变为 2.88？ | [01 P7 · 手算一次训练](https://char-lotte-xia.github.io/aisys-tutorial-for-babies/01-机器学习系统入门-逐页伴读.html#p7-note2) |
| 正向、反向算出相同结果，为什么还可能失分？ | [02 P14 · 看清题目要求](https://char-lotte-xia.github.io/aisys-tutorial-for-babies/02-自动微分-逐页伴读.html#p14-note1) |
| FlashAttention 哪些要会，哪些不用手算？ | [08 P6 · 最后一次课的澄清](https://char-lotte-xia.github.io/aisys-tutorial-for-babies/08-注意力优化-逐页伴读.html#p6-note1) |
| 通信选型和给定参数算耗时有何区别？ | [09 P49 · 两次课对照](https://char-lotte-xia.github.io/aisys-tutorial-for-babies/09-集合通信-逐页伴读.html#p49-note2) |

带时间的笔记按飞书课堂文字记录和对应课件整理，不含院内回放链接及逐字稿。早期批注也参考了 [8august8/sii-course 的逐讲复习要点](https://github.com/8august8/sii-course/blob/main/courses/ai-systems/review-notes.md)和[考试范围整理](https://github.com/8august8/sii-course/blob/main/courses/ai-systems/exam-scope.md)。

## 先试一条学习路线

- **第一次学训练**　从 01 的 P7 算出新权重 1.8，再到 02 的 P16–17 画出残差分支的两条路径。
- **分块矩阵乘**　从 03 的 P30 理解求和为什么能分段，再跟着 04 的 P100–111 算出左上四格，接着看 05 的 P24 起如何安排矩阵运算。
- **数据搬运**　在 03 的 P22–24 画出双缓冲时间线，再去 05 的 P6 标出 DMA 和 ALU，解释谁负责搬、谁负责算。
- **大模型推理**　从 07 的 P11 算一次注意力，接着看 08 的分块与缓存，到 12 看请求怎样排队，再到 13 的 P35–37 算推测解码何时能加速。
- **强化学习后训练**　从 14 的 P5–10 给四份补丁打分，接着看 P41–43 的更新时刻，再用 P81–83 比较训练效率。

## 分讲阅读

| 讲次 | PDF 讲义 | 页数 | 对照资料 |
| --- | --- | ---: | --- |
| 01 | [机器学习系统入门](dist/人工智能系统精读/01-机器学习系统入门-逐页讲义.pdf) | 52 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/01-introduction-to-mlsys.pdf) |
| 02 | [自动微分](dist/人工智能系统精读/02-自动微分-逐页讲义.pdf) | 47 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/02-automatic-differentiation.pdf) |
| 03 | [硬件加速](dist/人工智能系统精读/03-硬件加速-逐页讲义.pdf) | 45 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/03-hardware-acceleration.pdf) |
| 04 | [CUDA编程](dist/人工智能系统精读/04-CUDA编程-逐页讲义.pdf) | 134 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/04-cuda-programming.pdf) |
| 05 | [昇腾编程](dist/人工智能系统精读/05-昇腾编程-逐页讲义.pdf) | 43 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/05-ascend-programming.pdf) |
| 06 | [机器学习编译](dist/人工智能系统精读/06-机器学习编译-逐页讲义.pdf) | 70 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/06-ml-compilation.pdf) |
| 07 | [大语言模型入门](dist/人工智能系统精读/07-大语言模型入门-逐页讲义.pdf) | 70 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/07-introduction-llm.pdf) |
| 08 | [注意力优化](dist/人工智能系统精读/08-注意力优化-逐页讲义.pdf) | 53 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/08-attention-optimizations.pdf) |
| 09 | [集合通信](dist/人工智能系统精读/09-集合通信-逐页讲义.pdf) | 59 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/09-collective-communications.pdf) |
| 10 | [模型并行一](dist/人工智能系统精读/10-模型并行一-逐页讲义.pdf) | 116 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/10-model-parallelism-1.pdf) |
| 11 | [模型并行二](dist/人工智能系统精读/11-模型并行二-逐页讲义.pdf) | 51 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/11-model-parallelism-2.pdf) |
| 12 | [大模型推理服务一](dist/人工智能系统精读/12-大模型推理服务一-逐页讲义.pdf) | 44 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/12-llm-serving-1.pdf) |
| 13 | [大模型推理服务二](dist/人工智能系统精读/13-大模型推理服务二-逐页讲义.pdf) | 81 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/13-llm-serving-2.pdf) |
| 14 | [大模型强化学习后训练](dist/人工智能系统精读/14-大模型强化学习后训练-逐页讲义.pdf) | 85 | [原课件](https://syfeng.net/assets/teaching/system-for-ai/2026/14-post-training.pdf) |

## 生成带原图的个人离线版

使用 Python 3.10 或更新版本，在仓库根目录运行下列命令。首次生成会从课程官网读取 14 份 PDF，后续复用本地缓存。也可将同版本 PDF 按 `sources.txt` 中的文件名放进 `cache/`。

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 build.py --slides --output offline
```

打开 `offline/人工智能系统精读/index.html`，或使用同目录上一级的 ZIP。脚本会比对课件 SHA-256，若上游文件更新，先核对页数和内容是否变化，再调整笔记与校验值。

## 后续修订

修改 `FINAL_REVIEW.md` 后，若 `dist/` 中已有完整讲义，可运行 `python3 build.py --index-only` 更新复习页、目录和离线包。复习页按三级标题中的标签筛选，以加粗的「例 01」等编号划分解法。

每次推送到 `main` 时，GitHub Actions 会从源稿和原课件重建带图网站，校验通过后更新 `gh-pages` 并核对线上版本。若 `sources.txt` 未变，工作流复用已发布的逐页图片。课件版本变化时会按校验值重新下载并渲染。在本地运行 `python3 build.py --web --output offline/site` 可以预览同款网站。请在 `main` 修改源稿，发布分支由工作流维护。仓库里的离线下载包仍按下面的步骤生成并提交。

- `notes/classroom.txt` 每行一条课堂补充，依次填写 `课件号|页码|授课次序|时:分:秒|类型|标题|讲解`。同页可有多条。
- `notes/01.txt` 到 `notes/14.txt` 是讲解源稿。以 `@` 开头的行划分小节，其他每行对应一页，格式为 `标题|第一段/第二段|自测题|答案`。正文中用全角斜线或除号表示普通斜线或除法。
- 运行 `python3 build.py` 生成轻量下载版到 `dist/`，包含总目录、14 份 HTML、14 份 PDF 及压缩包。已有完整输出时，可用 `python3 build.py --only 3 4` 只重排指定讲次并重建全册索引和压缩包。
- 脚本检查书签、页码链接、讲解和自测内容，并校验 ZIP。提交源稿与公开版产物时，请保留 `cache/` 和 `offline/` 的忽略规则。
- 反馈勘误时请附上讲次和页码，例如「04 P107 第二轮累加」。

本仓库为独立学习笔记，中文讲解和自测由 AI 辅助编写。原课件及图示归原作者和相应权利人所有。例题中的教学假设与课件实测数据应分开看，代码未在目标 GPU 或昇腾设备上实测。
