# 修炼真解 · 代码实战练习题（Notebook 版）

一章一个 Jupyter 笔记本，在 VS Code 里直接打开做题。每个笔记本的结构：

1. **本章知识点**：修炼真解本章每节的知识点清单汇总，每节后面标出对应的题号。
2. **题目一览**：本章所有题的题号、难度和知识点。
3. **每道题四个格子**：题面 → 你的答案（写着 TODO 的代码格）→ 自测 → 解题引导（折叠，一次展开一步）。

笔记本按你 learning-log 里 `Step1——Python Fundamentals` 的命名方式，一章放进一个 Step 文件夹：

| 文件夹 | 笔记本 | 内容 | 题数 |
| --- | --- | --- | --- |
| Step1——Python Fundamentals | 第01章_Python基础与工程化.ipynb | W1–W8 | 14 |
| Step2——Data Structures and Algorithms | 第02章_数据结构与算法.ipynb | W9–W20 | 25 |
| Step3——Math and Scientific Computing | 第03章_数学基础与科学计算.ipynb | 3A–3E | 10 |
| Step4——Machine Learning | 第04章_机器学习.ipynb | W21–W28 | 13 |
| Step5——Deep Learning and PyTorch | 第05章_深度学习与PyTorch.ipynb | W29–W40 | 13 |
| Step6——Research Engineering | 第06章_科研工程.ipynb | W41–W43 | 5 |
| AppendixA——Must-Write Code | 附录A_手撕代码限时默写.ipynb | 14 段手撕代码（9 道新题 + 5 道重写前面的题） | 9 |
| AppendixB——Cheat Sheet Practice | 附录B_速查清单动手练习.ipynb | git bisect、PyTorch 报错 | 2 |

本文件夹（修炼真解练习题/）只放这份说明和「文档版」。

## 第一次使用

1. VS Code 里安装 Microsoft 的 **Python** 和 **Jupyter** 两个扩展。
2. 打开终端，建一个专用环境并装库（`.venv/` 已经在 learning-log 的 `.gitignore` 里）：

   ```bash
   cd ~/Desktop/learning-log
   python3 -m venv .venv
   source .venv/bin/activate
   pip install ipykernel numpy pandas scipy scikit-learn matplotlib torch pytest
   ```

3. VS Code「文件 → 打开文件夹」选 `learning-log`，打开任意一个 `.ipynb`，点右上角「选择内核」→「Python 环境」→ 选 `.venv`。

## 做一道题

1. 读题面，在「你的答案」格子里把 `raise NotImplementedError(...)` 和 `pass  # TODO` 换成你的实现，运行它。
2. 运行下面的「自测」格子：输出「x-x 自测通过」就做对了；报错就看是哪一行 `assert` 没过。
3. 卡住 15 分钟再点开「解题引导」的第 1 步，一次只展开一步。
4. 做完再对照参考答案：`~/Desktop/大模型申博计划/修炼真解练习题/solutions/`。
5. 每做完一题就提交一次，比如 `git add "Step2——Data Structures and Algorithms" && git commit -m "feat: 完成 2-7 重排链表"`。

## 注意

- **每次重新打开笔记本**：先运行最上面的导入格，再运行要做的那题。题面里写着「用 2-10 的 build_tree」「复用 4-1 的 Scaler」这类话时，也要先把那道题的答案格运行一遍。
- **不要用「全部运行」**：还没做的题，自测会报 `NotImplementedError`，「全部运行」碰到报错就会停下。
- **第 04 章**：开头有一格「本章依赖」，放的是第 03 章三个函数的参考实现，先运行它，也可以换成你自己写的版本。
- **1-13**：会在 Step1 文件夹里生成 `wordfreq_project/` 子文件夹，用 pytest 测试。
- **B-1**：在 `/tmp/xiulian_bisect` 下造练习仓库，不会动 learning-log。
- **文档版/**：放的是同样内容的 Markdown 和 Word 版。
- **pytest 版**：同一套自测的 pytest 版在 `~/Desktop/大模型申博计划/修炼真解练习题/`。
