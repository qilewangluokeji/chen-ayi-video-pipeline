#!/usr/bin/env python3
"""Chen Ayi video pipeline — the publishing checklist as code.

Rules come from the real channel (Chen Ayi / 陈阿姨说家常):
- title <= 16 chars including punctuation
- 4 clips x ~10s, 9:16 vertical, silent clips + one fixed voiceover
- tags: 3-5, last one always #陈阿姨说家常
- no treatment / cure / doctor wording
"""
import argparse
import sys

FIXED_TAG = "#陈阿姨说家常"
BANNED_WORDS = ["治疗", "医生", "根治", "治病", "包治", "疗效", "treatment", "cure"]
BANNED_TAGS = ["#治疗", "#医生", "#根治", "#热门", "#爆款"]
MAX_TITLE_LEN = 16


def count_title(title: str) -> int:
    return len(title)


def check_title(title: str) -> list[str]:
    errors = []
    if not title:
        errors.append("title is empty")
    if count_title(title) > MAX_TITLE_LEN:
        errors.append(f"title is {count_title(title)} chars, over the {MAX_TITLE_LEN} limit: {title}")
    for w in BANNED_WORDS:
        if w in title:
            errors.append(f"title contains banned word: {w}")
    return errors


def build_tags(core_tags: list[str]) -> list[str]:
    tags = [t if t.startswith("#") else f"#{t}" for t in core_tags]
    if FIXED_TAG not in tags:
        tags.append(FIXED_TAG)
    # keep 3-5 tags, fixed tag last
    tags = [t for t in tags if t != FIXED_TAG] + [FIXED_TAG]
    return tags[:5]


def check_tags(tags: list[str]) -> list[str]:
    errors = []
    if not (3 <= len(tags) <= 5):
        errors.append(f"need 3-5 tags, got {len(tags)}")
    if tags[-1] != FIXED_TAG:
        errors.append(f"last tag must be {FIXED_TAG}")
    for t in tags:
        if t in BANNED_TAGS:
            errors.append(f"banned tag: {t}")
    return errors


def check_script(clips: list[dict]) -> list[str]:
    """Each clip: {line, voiceover_seconds, clip_seconds}."""
    errors = []
    if len(clips) != 4:
        errors.append(f"need exactly 4 clips, got {len(clips)}")
    for i, c in enumerate(clips, 1):
        if not c.get("line"):
            errors.append(f"clip {i}: empty line")
        if c.get("voiceover_seconds", 0) > c.get("clip_seconds", 10):
            errors.append(
                f"clip {i}: voiceover {c['voiceover_seconds']}s longer than clip {c['clip_seconds']}s"
            )
        for w in BANNED_WORDS:
            if w in c.get("line", ""):
                errors.append(f"clip {i}: banned word {w}")
    return errors


def demo() -> None:
    title = "金窝银窝，不如老窝"
    print(f"title: {title} ({count_title(title)} chars)")
    print("title errors:", check_title(title) or "none")
    tags = build_tags(["金窝银窝不如老窝", "中老年情感", "母子", "生活小事"])
    print("tags:", " ".join(tags))
    print("tag errors:", check_tags(tags) or "none")
    clips = [
        {"line": "妈为啥不想搬去你家住", "voiceover_seconds": 3.40, "clip_seconds": 10},
        {"line": "不是嫌你家不好", "voiceover_seconds": 3.02, "clip_seconds": 10},
        {"line": "是怕给你添麻烦", "voiceover_seconds": 3.07, "clip_seconds": 10},
        {"line": "金窝银窝，不如自己的老窝", "voiceover_seconds": 3.91, "clip_seconds": 10},
    ]
    # demo uses 4 clips; full 7-line empathy scripts are split the same way in production
    print("script errors:", check_script(clips) or "none")
    print("demo OK")


def main() -> int:
    p = argparse.ArgumentParser(description="Chen Ayi video pipeline checks")
    p.add_argument("--title", default="", help="video title to check")
    p.add_argument("--check", action="store_true", help="check the given title")
    p.add_argument("--demo", action="store_true", help="run the demo checks")
    args = p.parse_args()
    if args.demo:
        demo()
        return 0
    if args.check:
        errs = check_title(args.title)
        print(f"{args.title!r}: {count_title(args.title)} chars")
        if errs:
            print("\n".join(f"- {e}" for e in errs))
            return 1
        print("title OK")
        return 0
    p.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
