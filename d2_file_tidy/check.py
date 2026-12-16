"""D2 自动验收器 —— 运行：python check.py

规则：不要改这个文件。
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

print("=" * 64)
print("D2 自动验收：file_tidy")
print("=" * 64)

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

for fn_name in ("classify", "plan_moves"):
    if not hasattr(solution, fn_name):
        print(f"\n[X] solution.py 里找不到 {fn_name} 函数。")
        print("    接口约定要求两个函数都要有，名字不能改。")
        sys.exit(1)

classify = solution.classify
plan_moves = solution.plan_moves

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


def c(name, expect):
    got = classify(name)
    assert got == expect, f"classify({name!r}) 应该是 {expect!r}，你返回了 {got!r}"


def c1(): c("photo.JPG", "图片")
def c2(): c("main.py", "代码")
def c3(): c("song.Mp3", "音频")
def c4(): c("report.final.pdf", "文档")
def c5(): c("archive.tar.gz", "压缩包")
def c6(): c("README", "其他")
def c7(): c(".gitignore", "其他")
def c8(): c("x.xyz", "其他")


def p9():
    r = plan_moves([])
    assert r == [], f"空列表应该返回 []，你返回了 {r!r}"


def p10():
    r = plan_moves(["a.jpg", "b.pdf"])
    expect = [("a.jpg", "图片/a.jpg"), ("b.pdf", "文档/b.pdf")]
    assert r == expect, f"应该是 {expect}\n            你的是 {r}"


def p11():
    r = plan_moves(["a.jpg", "a.jpg"])
    expect = [("a.jpg", "图片/a.jpg"), ("a.jpg", "图片/a_1.jpg")]
    assert r == expect, (
        f"重名时第二个应该加 _1，应该是 {expect}\n            你的是 {r}"
    )


def p12():
    r = plan_moves(["z.py", "a.jpg"])
    assert len(r) == 2, f"应该返回 2 项，你返回了 {len(r)} 项"
    assert r[0][0] == "z.py", (
        f"必须保持输入顺序，第一项应该是 z.py，你的是 {r[0][0]!r}"
    )


print()
case("classify：大写扩展名 .JPG → 图片", c1)
case("classify：.py → 代码", c2)
case("classify：混合大小写 .Mp3 → 音频", c3)
case("classify：多重点 report.final.pdf → 文档", c4)
case("classify：双重扩展 archive.tar.gz → 压缩包", c5)
case("classify：无扩展名 README → 其他", c6)
case("classify：隐藏文件 .gitignore → 其他", c7)
case("classify：未知扩展 .xyz → 其他", c8)
case("plan_moves：空列表 → []", p9)
case("plan_moves：基本映射（含中文分类名）", p10)
case("plan_moves：重名自动加 _1", p11)
case("plan_moves：保持输入顺序", p12)

print()
print("-" * 64)
total = passed + failed
print(f"结果：{passed}/{total} 通过")
if failed == 0:
    print("全部通过。运行 python solution.py 看看 demo 输出，再去 _reference 对比写法。")
    sys.exit(0)
else:
    print(f"还有 {failed} 条没过。改完再跑：python check.py")
    sys.exit(1)
