#!/usr/bin/env python3
"""由英霸 Wordloom 的 L1–L6.txt 產生 words.csv。
用法：python3 tools/build_words.py <gsat-english-review.github.io 資料夾> words.csv
注意：學生的進度記的是「第幾個字」，所以每一級的字數與順序不可改變；字數不符會停止。"""
import re, sys
N = [1029, 1048, 1075, 1066, 1075, 1078]
src, out = sys.argv[1:3]
rows = ["level,word,zh"]
for l, want in enumerate(N, 1):
    blocks = re.split(r"\n\s*\n", open(f"{src}/L{l}.txt", encoding="utf8").read().strip())
    if len(blocks) != want: sys.exit(f"L{l} 有 {len(blocks)} 個字，應為 {want}")
    for b in blocks:
        L = b.split("\n"); zs = []
        for x in L[1:]:
            if re.match(r"(例|相關|字根)", x): break
            zs.append(x.split(" | ")[0].strip().rstrip("| "))
        w = L[0].split(" | ")[0].strip()
        if "," in w: sys.exit("單字含逗號：" + w)
        rows.append(f"{l},{w},{' / '.join(zs[:2])}")
open(out, "w", encoding="utf8").write("\n".join(rows) + "\n")
print(len(rows) - 1, "字")
