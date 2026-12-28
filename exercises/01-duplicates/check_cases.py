"""运行少量样例；未完成骨架时给出提示，不展示解法。"""
from student import has_duplicate_students

CASES = [
    ([], False),
    (["s01"], False),
    (["s01", "s02"], False),
    (["s01", "s02", "s01"], True),
    (["s01", "S01"], False),
]


def main() -> int:
    passed = 0
    for index, (values, expected) in enumerate(CASES, start=1):
        original = values[:]
        try:
            actual = has_duplicate_students(values)
        except NotImplementedError:
            print("练习尚未完成；检查程序已正常启动。先在 student.py 中补充函数。")
            return 0
        except Exception as error:
            print(f"第 {index} 项运行出错：{type(error).__name__}: {error}")
            return 1
        if type(actual) is bool and actual == expected and values == original:
            passed += 1
            print(f"第 {index} 项通过")
        else:
            print(f"第 {index} 项未通过：输入={original!r}，预期={expected!r}，实际={actual!r}")
            if values != original:
                print("请检查：原列表被修改了。")
    print(f"{passed}/{len(CASES)} 项检查通过")
    return 0 if passed == len(CASES) else 1


if __name__ == "__main__":
    raise SystemExit(main())
