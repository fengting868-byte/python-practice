# D3 · 文本分块（chunk_text）

**练什么：** 字符串切片、循环边界（最容易写出死循环的一类题）、参数校验
**难度：** ⭐⭐⭐ ｜ **建议用时：** 60–90 分钟

> **这道题不是练习题，是项目零件。**
> 你寒假要做的 DocQA（文档问答）第一步就是把长文档切块。
> 切得好不好，直接决定检索准不准。所以这道题写扎实了，寒假少踩一半坑。

---

## 背景：为什么要"重叠"？

把一篇 10 万字的文档切成 500 字一块，问题来了：
> 一句话可能横跨两块的交界处 → "Transformer 的核心是自注意力"被切成 "Transformer 的核心是自" + "注意力机制……"
> 检索的时候，两块都只匹配到半句话，可能都排不进前几名。

解决办法是**相邻块重叠一段**：块 1 覆盖 0–500，块 2 覆盖 450–950，交界处的内容同时出现在两块里。

---

## 接口约定

```python
def chunk_text(text: str, size: int = 500, overlap: int = 50) -> list[str]:
    ...
```

## 规则

1. `size` 是**每块的最大字符数**，每块长度必须 `<= size`
2. 相邻两块**重叠恰好 `overlap` 个字符**（最后一块除外）
3. 所有块拼起来（去掉重叠部分）必须**完整覆盖原文，一个字符都不能少**
4. 最后一块装剩余的全部内容，长度可能小于 `size`
5. `text` 是空字符串 `""` → 返回 `[]`
6. `size <= 0` → 抛 `ValueError`
7. `overlap < 0` → 抛 `ValueError`
8. `overlap >= size` → 抛 `ValueError`（否则窗口不前进，会死循环）

## 验收

```bat
python check.py
```
必须 9 条全部 `[PASS]`。

---

## 三级提示

<details>
<summary>L1 · 你需要用到的 3 个工具</summary>

- 字符串切片：`text[start:end]`
- `min(a, b)` 取较小值
- `while` 循环 + 一个"起点"变量

</details>

<details>
<summary>L2 · 最关键的一步</summary>

**窗口怎么往前挪？**
```python
start = end - overlap
```
不是 `start = start + size`。
因为下一块要从"上一块结尾往回退 overlap 个字"的地方开始。

自己验算一遍：`size=5, overlap=2`
- 第 1 块 `[0:5]`
- 第 2 块应该从 `5-2=3` 开始 → `[3:8]`
- 第 3 块从 `8-2=6` 开始 → `[6:11]`

</details>

<details>
<summary>L3 · 完整思路</summary>

1. 三个 `if` 做参数校验，不合法就 `raise ValueError("说明")`
2. `if not text: return []`
3. `chunks = []`；`start = 0`；`n = len(text)`
4. `while start < n:`
5. `end = min(start + size, n)`
6. `chunks.append(text[start:end])`
7. `if end >= n: break`  ← 这一行是防死循环的安全阀
8. `start = end - overlap`
9. `return chunks`

第 7 步想一想：如果不写，最后一轮会发生什么？（`end` 已经是 `n`，`start = n - overlap` 仍然 `< n`，于是永远循环下去。）

</details>

---

## 最容易犯的三个错

1. **死循环**——忘了 `break`，或者 `start` 用 `start + size` 却不是 `end - overlap`
   > ⚠️ 如果你跑 `check.py` **卡住不动超过 10 秒**，基本就是这个错。
   > 按 **Ctrl + C** 停下来（不是关窗口），回去看 L2 的 `start = end - overlap` 和 L3 的第 7 步 `break`。
   > 死循环是新手最容易被劝退的一种失败——它不报错，只是"没反应"。知道它是死循环，就不会慌。
2. **最后一块重复**——循环把最后的尾巴又切了一次
3. **校验顺序错**——先判断 `overlap >= size` 再判断 `size <= 0`，`size=0` 时会算出奇怪的错误信息

---

## 提交

全绿后回我：
1. 为什么 `start = end - overlap` 而不是 `start = start + size`
2. 如果 `overlap = 0`，相邻块还能保证"跨界的句子"被检索到吗
3. **如果文档是 100 万字，这个函数一次把所有块放进内存，会有什么问题？**（想不出来也没关系，寒假 W1 我会讲流式处理）
