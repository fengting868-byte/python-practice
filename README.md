# Python 练习仓库

我是一名计算机专业大三学生，从 2026-12-02 开始自学 Python 的记录。

## 项目

### tidy.py — 文件整理工具

把文件夹里的文件按扩展名分类，自动移到对应子目录。

**用法：**

    # 预览（只显示会怎么移动，不真动）
    python tidy.py <文件夹>

    # 真的移动
    python tidy.py <文件夹> --move

**示例：**

    > python tidy.py tidy_test
    archive.tar.gz  ->  压缩包/archive.tar.gz
    image.png  ->  图片/image.png
    main.py  ->  代码/main.py
    notes  ->  其他/notes

**依赖：** Python 3，只用标准库（不需要 pip install）

**已知局限：**

- 分类规则写死了
- 移动后没有备份和撤销
- 重名处理只在本次运行内有效

### 其他练习

| 目录 | 内容 | 测试 |
|---|---|---|
| `d1_wordcount/` | 词频统计 top_words | check.py 8/8 |
| `d2_file_tidy/` | classify + plan_moves | check.py 12/12 |
| `d3_chunk_text/` | 文本分块 chunk_text | check.py 9/9 |
| `day2/` | 词频统计迭代 + pytest 测试 + AI 代码审查脚本 | pytest 6 passed |

## 我踩过的坑（节选）

- 未保存就运行 → 跑的是旧文件
- 文件名拼错（`text.py` / `tesr_wc.py`）
- `counts = []` 写成列表，应该是 `{}` 字典
- `strip()` 不带参数只去空格，不去标点
- `os.listdir` 会把文件夹也当文件 → `shutil.move` 把文件夹搬进自己