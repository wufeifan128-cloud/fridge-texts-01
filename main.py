"""The Fridge Texts at 3AM 参赛入口，160 字符内。"""
from pathlib import Path

# 修订：站着吃不算数是午夜厨房通病；冰箱干巴巴邀功，微微黏人。
LINE = (
    "3am. You ate standing up so it wouldn't count; the cheese counted, "
    "and I'd like some credit for keeping it cold."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
