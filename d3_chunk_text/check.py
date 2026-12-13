"""D3 自动验收器 —— 运行：python check.py

规则：不要改这个文件。
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

print("=" * 64)
print("D3 自动验收：chunk_text")
print("=" * 64)
print("提示：如果这里卡住超过 10 秒没有输出，说明你的 while 循环没有前进")
print("      （最常见的原因：忘了 `if end >= n: break`）。")
print("      按 Ctrl + C 停掉，回去看 README 里 L2/L3 的最后一步。")
print()

sys.path.insert(0, HERE)
try:
    import solution
except SyntaxError as e:
    print("\n[X] solution.py 有语法错误：")
    print(f"    {e}")
    sys.exit(1)
except Exception as e:
    print(f"\n[X] 导入 solution.py 时出错：{type(e).__name__}: {e}")
    sys.exit(1)

if not hasattr(solution, "chunk_text"):
    print("\n[X] solution.py 里找不到 chunk_text 函数。")
    sys.exit(1)

chunk_text = solution.chunk_text

passed = 0
failed = 0


def case(desc, fn):
    global passed, failed
    try:
        fn()
        passed += 1
        print(f"  [PASS] {desc}")
    except AssertionError as e:
        failed += 1
        print(f"  [FAIL] {desc}")
        if str(e):
            print(f"         -> {e}")
    except Exception as e:
        failed += 1
        print(f"  [ERROR] {desc}")
        print(f"         -> {type(e).__name__}: {e}")


def t1_basic():
    got = chunk_text("abcdefghij", size=5, overlap=2)
    expect = ["abcde", "defgh", "ghij"]
    assert got == expect, f"应该切成 {expect}\n            你切的是 {got}"


def t2_empty():
    got = chunk_text("", size=500, overlap=50)
    assert got == [], f"空字符串应该返回 []，你返回了 {got!r}"


def t3_short_text():
    got = chunk_text("abc", size=600, overlap=100)
    assert got == ["abc"], f"文本比 size 短时应该返回 ['abc']，你返回了 {got}"


def t4_no_overlap():
    got = chunk_text("abcdefghij", size=5, overlap=0)
    expect = ["abcde", "fghij"]
    assert got == expect, f"overlap=0 应该切成 {expect}，你切的是 {got}"


def t5_overlap_one():
    got = chunk_text("abcdefg", size=3, overlap=1)
    expect = ["abc", "cde", "efg"]
    assert got == expect, f"应该切成 {expect}，你切的是 {got}"


def t6_size_zero():
    try:
        chunk_text("abc", size=0, overlap=0)
    except ValueError:
        return
    except Exception as e:
        raise AssertionError(f"size=0 应该抛 ValueError，你抛的是 {type(e).__name__}")
    raise AssertionError("size=0 时没有报错，应该 raise ValueError")


def t7_overlap_too_big():
    try:
        chunk_text("abcdef", size=5, overlap=5)
    except ValueError:
        return
    except Exception as e:
        raise AssertionError(
            f"overlap >= size 应该抛 ValueError（否则会死循环），你抛的是 {type(e).__name__}"
        )
    raise AssertionError("overlap >= size 时没有报错，应该 raise ValueError")


def t8_negative_overlap():
    try:
        chunk_text("abcdef", size=5, overlap=-1)
    except ValueError:
        return
    except Exception as e:
        raise AssertionError(f"overlap<0 应该抛 ValueError，你抛的是 {type(e).__name__}")
    raise AssertionError("overlap<0 时没有报错，应该 raise ValueError")


def t9_properties():
    text = "".join(chr(ord("a") + i % 26) for i in range(2000))
    size, overlap = 100, 20
    chunks = chunk_text(text, size=size, overlap=overlap)

    assert chunks, "2000 字的文本不应该返回空列表"
    for i, c in enumerate(chunks):
        assert len(c) <= size, f"第 {i+1} 块长度 {len(c)} 超过了 size={size}"
    for i in range(len(chunks) - 1):
        assert len(chunks[i]) == size, f"第 {i+1} 块（非最后一块）长度应该是 {size}"
        tail = chunks[i][-overlap:]
        head = chunks[i + 1][:overlap]
        assert tail == head, (
            f"第 {i+1} 块和第 {i+2} 块的重叠不一致：\n"
            f"             上一块结尾 {tail!r}\n"
            f"             下一块开头 {head!r}"
        )
    # 拼回去必须等于原文（按 size-overlap 的步长取每块的非重叠部分）
    rebuilt = ""
    for i, c in enumerate(chunks):
        if i == len(chunks) - 1:
            rebuilt += c[overlap:] if i > 0 else c
        else:
            rebuilt += c if i == 0 else c[overlap:]
    assert rebuilt == text, (
        f"所有块拼回去应该等于原文（长度 {len(text)}），拼出来是 {len(rebuilt)}\n"
        f"             说明有字符丢失或重复"
    )


print()
case("基本切分（size=5, overlap=2）", t1_basic)
case("空字符串 → []", t2_empty)
case("文本短于 size → 一块", t3_short_text)
case("overlap=0 无重叠", t4_no_overlap)
case("overlap=1 逐字滑动", t5_overlap_one)
case("size=0 抛 ValueError", t6_size_zero)
case("overlap>=size 抛 ValueError", t7_overlap_too_big)
case("overlap<0 抛 ValueError", t8_negative_overlap)
case("性质测试：长度/重叠/不丢字（2000 字）", t9_properties)

print()
print("-" * 64)
total = passed + failed
print(f"结果：{passed}/{total} 通过")
if failed == 0:
    print("全部通过。运行 python solution.py 看 demo，再去 _reference 对比写法。")
    sys.exit(0)
else:
    print(f"还有 {failed} 条没过。改完再跑：python check.py")
    sys.exit(1)
