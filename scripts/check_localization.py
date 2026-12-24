#!/usr/bin/env python3
"""Check bilingual index parity without contacting external services / 离线检查双语清单一致性。"""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ENTRY = re.compile(r"^- \*\*\[(.*?)\]\((.*?)\)\*\* – (.+)$")
HEADING = re.compile(r"^#{2,3} (\d+(?:\.\d+)?\.?) (.+)$")
TAG = re.compile(r"\s+`(OSS|FREE|FREEMIUM|PAID|WEB|AI)`$")
ANCHOR = re.compile(r'^<a name="([^"]+)"></a>$')
LOCAL_FRAGMENT = re.compile(r"\]\(#([^)]*)\)")


def slug(text):
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def parse(path, chinese=False):
    section = None
    headings, entries, anchors, fragments, errors = [], [], set(), set(), []
    for num, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if match := HEADING.match(line):
            section = match[1]
            headings.append((section, slug(f"{section} {match[2]}")))
        if match := ANCHOR.match(line):
            if match[1] in anchors:
                errors.append(f"{path.name}:{num}: duplicate anchor {match[1]}")
            anchors.add(match[1])
        fragments.update(LOCAL_FRAGMENT.findall(line))
        if not line.startswith("- **["):
            continue
        match = ENTRY.match(line)
        if not match or section is None:
            errors.append(f"{path.name}:{num}: malformed tool entry")
            continue
        name, url, description = match.groups()
        tags = []
        while match := TAG.search(description):
            tags.insert(0, match[1])
            description = description[:match.start()]
        if not description.strip() or (chinese and not re.search(r"[\u3400-\u9fff]", description)):
            errors.append(f"{path.name}:{num}: missing localized description for {name}")
        entries.append((section, name, url, tuple(tags)))
    return headings, entries, anchors, fragments, errors


def main():
    en, zh = (parse(ROOT / "README.md"), parse(ROOT / "README.zh-CN.md", chinese=True))
    errors = en[4] + zh[4]
    if [h[0] for h in en[0]] != [h[0] for h in zh[0]]:
        errors.append("Section numbers/order differ / 分类编号或顺序不一致")
    if en[1] != zh[1]:
        for index, pair in enumerate(zip(en[1], zh[1]), 1):
            if pair[0] != pair[1]:
                errors.append(f"First differing entry / 首个不一致条目 #{index}: {pair!r}")
                break
        errors.append(f"Entry counts / 条目数量: EN={len(en[1])}, ZH={len(zh[1])}")
    for anchor in {h[1] for h in en[0]} | zh[3]:
        if anchor not in zh[2]:
            errors.append(f"Missing Chinese anchor / 中文锚点缺失: {anchor}")
    for file, link in [
        ("README.md", "README.zh-CN.md"),
        ("README.zh-CN.md", "README.md"),
        ("CONTRIBUTING.md", "CONTRIBUTING.zh-CN.md"),
        ("CONTRIBUTING.zh-CN.md", "CONTRIBUTING.md"),
        ("CODE_OF_CONDUCT.md", "CODE_OF_CONDUCT.zh-CN.md"),
        ("CODE_OF_CONDUCT.zh-CN.md", "CODE_OF_CONDUCT.md"),
    ]:
        if not (ROOT / link).is_file() or f"]({link})" not in (ROOT / file).read_text(encoding="utf-8"):
            errors.append(f"Missing language switch / 语言切换链接缺失: {file} -> {link}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    categories = sum(h[0].endswith(".") for h in en[0])
    print(f"Localization parity OK / 双语一致性通过: {categories} categories, {len(en[1])} entries, {len(zh[2])} anchors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
