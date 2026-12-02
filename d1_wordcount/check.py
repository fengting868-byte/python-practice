"""D1 自动验收器 —— 运行：python check.py

规则：不要改这个文件。它不改、也不看你的实现细节，只按 README 的约定检查行为。
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INPUT = os.path.join(HERE, "input.txt")

print("=" * 64)
print("D1 自动验收：wordcount")
print("=" * 64)

# ---- 1. 能不能 import 你的 solution ----
sys.path.insert(0, HERE)
try:
    import solution
except SyntaxError as e:
    print("\n[X] solution.py 有语法错误，Python 根本读不了它：")
    print(f"    {e}")
    print("\n    重点检查：中文标点（， ： “ ”）、括号是否成对、引号是否闭合。")
    sys.exit(1)
except Exception as e:
    print(f"\n[X] 导入 solution.py 时出错：{type(e).__name__}: {e}")
    sys.exit(1)

if not hasattr(solution, "top_words"):
    print("\n[X] solution.py 里找不到 top_words 这个函数。")
    print("    接口约定要求函数名必须是 top_words，参数是 (path, n=10)。")
    sys.exit(1)

top_words = solution.top_words

# ---- 2. 一个小的用例框架 ----
passed = 0
failed = 0


def case(desc, fn):
    """跑一个用例。fn 里用 assert 断言，不抛异常就算通过。"""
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


# ---- 3. 用例 ----

def t1_return_type():
    r = top_words(INPUT)
    assert isinstance(r, list), f"应该返回 list，你返回了 {type(r).__name__}"
    assert len(r) > 0, "返回了空列表，检查一下文件有没有读到"
    first = r[0]
    assert isinstance(first, tuple) and len(first) == 2, (
        f"列表元素应该是 (单词, 次数) 二元组，你的是 {first!r}"
    )
    assert isinstance(first[0], str) and isinstance(first[1], int), (
        f"元组应该是 (str, int)，你的是 ({type(first[0]).__name__}, {type(first[1]).__name__})"
    )


def t2_top5():
    # 注意第一条和第二条：fox 和 the 都是 5 次，靠字母序决定谁在前面。
    # 只写 reverse=True 不写第二排序键的实现，这一条会挂。
    r = top_words(INPUT)
    expect = [("fox", 5), ("the", 5), ("dog", 4), ("lazy", 2), ("quick", 2)]
    assert r[:5] == expect, f"前 5 个应该是 {expect}\n            你的是 {r[:5]}"


def t3_n_param():
    r = top_words(INPUT, n=1)
    assert len(r) == 1, f"n=1 应该只返回 1 个，你返回了 {len(r)} 个"
    assert r[0] == ("fox", 5), f"n=1 应该是 ('fox', 5)，你的是 {r[0]!r}"


def t4_n_3():
    r = top_words(INPUT, n=3)
    assert len(r) == 3, f"n=3 应该返回 3 个，你返回了 {len(r)} 个"


def t5_case_insensitive():
    r = dict(top_words(INPUT, n=100))
    assert r.get("the") == 5, (
        f"'The' 和 'the' 应该合并计数，the 应该出现 5 次。你的是 {r.get('the')!r}"
    )
    assert "The" not in r, "'The' 不该单独出现，说明没有转小写"


def t6_short_words_filtered():
    r = dict(top_words(INPUT, n=100))
    for bad in ("a", "is", "of", "in"):
        assert bad not in r, f"长度小于 3 的词 '{bad}' 不该被统计，但它出现了"


def t7_punctuation():
    r = dict(top_words(INPUT, n=100))
    assert "dog." not in r and "amused," not in r, (
        "单词首尾的标点没去掉，结果里出现了带标点的词"
    )
    assert r.get("dog") == 4, f"去掉标点后 dog 应该是 4 次，你的是 {r.get('dog')!r}"


def t8_file_not_found():
    missing = os.path.join(HERE, "这个文件不存在.txt")
    try:
        top_words(missing)
    except FileNotFoundError:
        return
    except Exception as e:
        raise AssertionError(
            f"文件不存在时应该抛 FileNotFoundError，你抛的是 {type(e).__name__}"
        )
    raise AssertionError("文件不存在时没有报错——说明你在函数里把错误吞掉了（不要把 try 写进函数里）")


print()
case("返回值类型正确（list / (str,int)）", t1_return_type)
case("前 5 名完全正确（含并列时的字母序）", t2_top5)
case("n 参数生效（n=1）", t3_n_param)
case("n 参数生效（n=3）", t4_n_3)
case("大小写合并", t5_case_insensitive)
case("短词被过滤（len < 3）", t6_short_words_filtered)
case("标点被去掉", t7_punctuation)
case("文件不存在时抛 FileNotFoundError", t8_file_not_found)

# ---- 4. 汇总 ----
total = passed + failed
print()
print("-" * 64)
print(f"结果：{passed}/{total} 通过")
if failed == 0:
    print("全部通过。接下来做两件事：")
    print("  1) 运行 python solution.py，确认打印格式是 '1. fox  5' 这样")
    print("  2) 去 drills/_reference/d1_solution.py 对比写法（先自己复盘再看）")
    sys.exit(0)
else:
    print(f"还有 {failed} 条没过。按上面的提示改，改完再跑：python check.py")
    sys.exit(1)
