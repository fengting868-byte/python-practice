"""D3 · chunk_text —— 你的答案写在这个文件里。

规则：
  - 不要改函数名 chunk_text，不要改参数列表
  - 写完运行：python check.py
  - 这是你寒假 DocQA 项目的第一个零件，写扎实一点
"""


def chunk_text(text, size=500, overlap=50):
    # ① 三个参数校验（不合法就 raise ValueError）
    if size <= 0:
        raise ValueError("size 必须大于 0")
    if overlap < 0:
        raise ValueError("overlap 不能为负")
    if overlap >= size:
        raise ValueError("overlap 必须小于 size，否则会死循环")

    # ② 空文本直接返回空列表
    if not text:
        return []

    chunks = []
    start = 0
    n = len(text)

    # ③ 只要起点还没到末尾，就继续切
    while start < n:
        end = min(start + size, n)              # 这一块的结尾；但别超过文本长度
        chunks.append(text[start:end])  # 把这一块切下来，存进 chunks
        if end >= n:                        # 如果已经切到末尾了
            break
        start = end - overlap                    # 下一块的起点（要留出 overlap）

    return chunks