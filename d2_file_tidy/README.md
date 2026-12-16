# D2 · 文件整理器（file_tidy）

**练什么：** 字符串/扩展名处理、字典映射、状态累积、边界情况
**难度：** ⭐⭐⭐ ｜ **建议用时：** 90 分钟（可以分两次做）

> **重要：这是一道"纯函数"题。不许真的去 `shutil.move` 文件。**
> 真实工程里，这种"先算出计划、再执行"的设计叫 **dry-run（空跑）**——
> 出错了不会毁掉用户的数据。这也是为什么测试能跑：它不碰你的硬盘。

---

## 需求

写两个函数：一个判断文件属于哪个类别，一个算出"每个文件该被移动到哪"。

## 接口约定

```python
def classify(filename: str) -> str:
    ...

def plan_moves(filenames: list[str]) -> list[tuple[str, str]]:
    ...
```

## 分类表（必须完全一致，测试按这张表打分）

| 分类 | 扩展名 |
|---|---|
| 图片 | `.jpg` `.jpeg` `.png` `.gif` `.bmp` `.webp` `.svg` |
| 文档 | `.pdf` `.doc` `.docx` `.txt` `.md` `.ppt` `.pptx` `.xls` `.xlsx` |
| 音频 | `.mp3` `.wav` `.flac` `.m4a` |
| 视频 | `.mp4` `.mkv` `.avi` `.mov` |
| 压缩包 | `.zip` `.rar` `.7z` `.tar` `.gz` |
| 代码 | `.py` `.js` `.ts` `.java` `.c` `.cpp` `.h` `.html` `.css` `.json` `.sql` |
| 其他 | 以上都不是（含没有扩展名的） |

## 规则

**classify：**
1. 大小写不敏感（`.JPG` `.Jpg` 都算图片）
2. 只看**最后一个**扩展名：`archive.tar.gz` → `.gz` → 压缩包；`report.final.pdf` → `.pdf` → 文档
3. 没有扩展名（如 `README`）→ `其他`
4. 以点开头的隐藏文件（如 `.gitignore`）→ `其他`

**plan_moves：**
1. 返回 `[(原文件名, 目标相对路径)]`，**顺序与输入顺序完全一致**
2. 目标路径格式：`分类/原文件名`，例如 `图片/photo.jpg`
3. **重名处理**：同一个目标路径已经出现过，就插 `_1`、`_2`（插在扩展名之前）
   - 输入 `["a.jpg", "a.jpg"]` → `图片/a.jpg`、`图片/a_1.jpg`
4. 空列表 → 空列表

## 验收

```bat
python check.py
```
必须 12 条全部 `[PASS]`。

---

## 三级提示

<details>
<summary>L1 · 你需要用到的 4 个工具</summary>

- `import os` + `os.path.splitext(name)` → `("report.final", ".pdf")`
- `.lower()` 做大小写不敏感
- 一个 `dict`：`{".jpg": "图片", ".pdf": "文档", ...}`
- 一个 `set` 记录"已经用过的目标路径"

</details>

<details>
<summary>L2 · 两个关键点</summary>

**用扩展名直接查表，别写 7 个 if：**
```python
EXT_TO_CAT = {
    ".jpg": "图片", ".png": "图片", ".pdf": "文档",
    # ...
}
cat = EXT_TO_CAT.get(ext, "其他")
```
`.get(ext, "其他")` 的意思是：查到了就返回，查不到返回默认值 `"其他"`。
这就是字典比 if-elif 链好看的地方。

**重名要靠 set 记住：**
```python
used = set()
if target in used:
    # 拆开名字，加 _1 再试
```

</details>

<details>
<summary>L3 · 完整思路</summary>

**classify：**
1. `ext = os.path.splitext(filename)[1].lower()`
2. `return EXT_TO_CAT.get(ext, "其他")`

**plan_moves：**
1. `used = set()`；`plan = []`
2. `for name in filenames:`
3. `cat = classify(name)`；`target = f"{cat}/{name}"`
4. `while target in used:` → 用 `os.path.splitext(name)` 拆成 base 和 ext，`target = f"{cat}/{base}_{i}{ext}"`，`i` 递增
5. `used.add(target)`；`plan.append((name, target))`
6. `return plan`

注意第 4 步的 `while` 不能写成 `if`——万一 `a_1.jpg` 本身也在输入里呢？（这就是 check 之外你可能想到的边界。）

</details>

---

## 提交

全绿后回我三句话：
1. 你为什么用 `dict` 而不是 `if/elif` 链
2. `used` 这个 `set` 如果不写，哪条测试会挂
3. **除了 check 里的情况，你还能想到哪种奇怪的文件名会让这个程序出错？**

第 3 题是这道题的真价值。想一想：`a..jpg`？`图片.jpg.exe`？`a.jpg `（末尾有空格）？
