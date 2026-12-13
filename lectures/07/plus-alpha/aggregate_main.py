import json
import statistics
from collections import defaultdict

rows = [json.loads(l) for l in open("main_results.jsonl", encoding="utf-8")]
by = defaultdict(list)
for r in rows:
    by[r["model"]].append(r)

for model, rs in by.items():
    secs = sorted(r["seconds"] for r in rs)
    cuts = sum(1 for r in rs if r["finish_reason"] in ("max_tokens", "MAX_TOKENS"))
    print(f"== {model} ==")
    print(f"件数 {len(rs)} / 途中切れ {cuts}件")
    print(f"時間 平均{statistics.mean(secs):.2f}秒 中央値{statistics.median(secs):.2f}秒 最大{max(secs):.2f}秒")
    print(f"入力合計 {sum(r['input_tokens'] or 0 for r in rs)} / 出力合計 {sum(r['output_tokens'] or 0 for r in rs)}")
    print(f"字数 平均{statistics.mean(r['chars'] for r in rs):.0f}字 中央値{statistics.median(r['chars'] for r in rs):.0f}字")