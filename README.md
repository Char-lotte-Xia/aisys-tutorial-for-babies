# 人工智能系统 · 零基础逐页精读

**[在线阅读 01–14 讲](https://char-lotte-xia.github.io/aisys-tutorial-for-babies/)**　·　[查看部署进度](https://github.com/Char-lotte-Xia/aisys-tutorial-for-babies/actions/workflows/pages.yml)

跟着上海创智学院 Siyuan Feng 的 [System for Artificial Intelligence 2026 课程](https://syfeng.net/pages/teaching.html) 学习。第 01–14 讲共 **950 页讲解、950 道自测**。在线版每页直接显示对应课件图，点击图片可以放大。下方是中文拆解和可展开的自测题。

**[下载 14 讲精读包](https://github.com/Char-lotte-Xia/aisys-tutorial-for-babies/raw/refs/heads/main/dist/人工智能系统01-14精读.zip)**

解压后用浏览器打开 `index.html`，可以跨讲搜索、按小节跳转。网页里的绿色自测框可展开答案。PDF 适合做批注，每页都有对应原课件的链接。仓库中的轻量下载包只含讲解、自测与原课件链接，带图离线版可按下方步骤生成。部分浏览器会忽略 PDF 页码链接，此时按讲义右上角的页码定位。

## 按课堂提示复习

在全册搜索「课堂重点」「复习提示」或「范围提醒」，可以找到 36 处黄色批注。日期对应上课当天，页码对应课件。例如，12 月 24 日讲的树形验证在课件 13 的 P45。课件 14 的强化学习后训练暂未匹配到对应回放。

- **课堂重点**提炼授课主线。第一讲参考 9 月 17 日的飞书智能纪要，时分秒指合并回放的章节起点。例如 01 P8 的张量属性可从 01:39:57 回看。
- **复习提示**把知识点改写成可手算、可画图的练习。例题数字为辅助说明，不能据此预测原题。
- **范围提醒**只针对具体问题。「分段」时间从对应小段开头起算。课堂略讲的内容仍可能需要掌握，考试范围以老师最新通知为准。

感谢 [8august8/sii-course 的逐讲复习要点](https://github.com/8august8/sii-course/blob/main/courses/ai-systems/review-notes.md)和[课堂考试范围整理](https://github.com/8august8/sii-course/blob/main/courses/ai-systems/exam-scope.md)。后续课次主要依据这两份资料与课件对照整理，未逐条核听原录音。批注均为学习笔记，不是逐字引文。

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

每次推送到 `main` 时，GitHub Actions 会从源稿和原课件重建带图网站，校验通过后更新 `gh-pages` 并核对线上版本。若 `sources.txt` 未变，工作流复用已发布的逐页图片。课件版本变化时会按校验值重新下载并渲染。在本地运行 `python3 build.py --web --output offline/site` 可以预览同款网站。请在 `main` 修改源稿，发布分支由工作流维护。仓库里的离线下载包仍按下面的步骤生成并提交。

- `notes/01.txt` 到 `notes/14.txt` 是讲解源稿。以 `@` 开头的行划分小节，其他每行对应一页，格式为 `标题|第一段/第二段|自测题|答案`。正文中用全角斜线或除号表示普通斜线或除法。
- 运行 `python3 build.py` 生成轻量下载版到 `dist/`，包含总目录、14 份 HTML、14 份 PDF 及压缩包。已有完整输出时，可用 `python3 build.py --only 3 4` 只重排指定讲次并重建全册索引和压缩包。
- 脚本检查书签、页码链接、讲解和自测内容，并校验 ZIP。提交源稿与公开版产物时，请保留 `cache/` 和 `offline/` 的忽略规则。
- 反馈勘误时请附上讲次和页码，例如「04 P107 第二轮累加」。

本仓库为独立学习笔记，中文讲解和自测由 AI 辅助编写。原课件及图示归原作者和相应权利人所有。例题中的教学假设与课件实测数据应分开看，代码未在目标 GPU 或昇腾设备上实测。
