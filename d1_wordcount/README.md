# D1 · 词频统计（wordcount）

**练什么：** 读文件、字典计数、排序（带次序规则）、异常处理
**难度：** ⭐⭐ ｜ **建议用时：** 60–90 分钟（第一次写不出来是正常的）

---

## 需求

实现一个函数：给一个文本文件路径，统计每个单词出现的次数，返回出现最多的前 N 个。

## 接口约定（必须一字不差）

```python
def top_words(path: str, n: int = 10) -> list[tuple[str, int]]:
    ...
```

## 规则（这就是"需求文档"，没有歧义）

1. 把全文转成小写（`The` 和 `the` 算同一个词）
2. 按空白切词
3. **去掉单词首尾的标点**（`dog.` 要算成 `dog`，`amused,` 要算成 `amused`）
4. **忽略长度小于 3 的词**（`a`、`is`、`of` 不算）
5. 排序规则：**出现次数降序；次数相同的，按字母升序**
6. 返回前 `n` 个，格式是 `[("fox", 5), ("dog", 4), ...]`
7. 文件不存在时，**让 `FileNotFoundError` 自然抛出**（不要在函数里吞掉）
8. `if __name__ == "__main__":` 里调用它，打印成：
   ```
   1. fox             5
   2. the             5
   3. dog             4
   ```
   （文件名固定为 `input.txt`，文件不存在时打印一句友好提示，程序不能崩）

> **注意第 1、2 名：`fox` 和 `the` 都出现 5 次。**
> 必须有第二排序键（字母升序）才能让 `fox` 排在 `the` 前面。
> 这是故意设计的——`sorted(..., reverse=True)` 单独用是过不了的。

## 验收

```bat
python check.py
```
必须全部 `[PASS]`（共 8 条）。

---

## 三级提示（卡住 45 分钟再用，用完要合上重写）

<details>
<summary>L1 · 你需要用到的 5 个工具</summary>

- `with open(path, "r", encoding="utf-8") as f:` + `f.read()`
- `text.lower().split()`
- `str.strip()` 配合 `import string` 里的 `string.punctuation`
- `dict` 计数
- `sorted(...)`

</details>

<details>
<summary>L2 · 两个关键点</summary>

**计数：**
```python
counts[w] = counts.get(w, 0) + 1
```
为什么不能写 `counts[w] = counts[w] + 1`？——第一次遇到某个词时，`counts[w]` 还不存在，会抛 `KeyError`。

**排序要同时满足"次数降序 + 字母升序"：**
```python
sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
```
`key` 返回一个元组时，Python 会先比第一个，相等再比第二个。
`-kv[1]` 是在"取负"——负得越多排越前，于是次数大的排前面，就不用写 `reverse=True` 了。

</details>

<details>
<summary>L3 · 完整思路（仍然不给代码）</summary>

1. `try:` 里 `open` + `read`；`except FileNotFoundError:` 打印提示
2. 小写 → `split()` → 得到一个单词列表
3. 新建空字典 `counts = {}`
4. `for` 循环遍历单词：先 `strip` 掉标点，`if len(w) >= 3` 才计数
5. `ranked = sorted(counts.items(), key=..., )`
6. `return ranked[:n]`
7. `main` 里 `for i, (w, c) in enumerate(..., 1):` 用 `f"{w:<15}"` 左对齐

</details>

---

## 常见坑（你以前全踩过）

- 中文标点 → `SyntaxError`。输入法切英文（错题本 E-005）
- 文件后缀被隐藏，真名是 `.py.txt`（E-001）
- `sorted` 只写 `reverse=True`，次数相同的词顺序不稳定 → check 里有一条专门测这个
- 排序写成了对 `counts`（字典）排，而不是 `counts.items()`

---

## 提交

跑出全绿之后，回我三句话：
1. 你的 `sorted` 那行是怎么写的
2. `counts.get(w, 0)` 里的 `0` 是干嘛的
3. 你觉得 `check.py` 里哪条测试最容易被漏掉

第 3 个问题是重点。**能想到别人想不到的测试，比写对这道题更值钱。**
