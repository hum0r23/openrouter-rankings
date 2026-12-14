#!/usr/bin/env python3
"""抓取 OpenRouter Rankings Benchmarks API，生成本地快照。

产物：
  1. snapshot.json          —— 页面运行时优先加载的同域快照
  2. index.html 内嵌快照块   —— /* __SNAPSHOT_BEGIN__ */ … /* __SNAPSHOT_END__ */ 之间

解析逻辑与 index.html 里的 buildData() 保持一致：
  · 现行结构  data.aaData.indexes.<dim_key>[]        共 11 个维度
  · 编码维度  data.aaData.codingSignal.models[]      FrontierCode-AA 2.0（0–1 fraction → ×100）
  · 旧结构    data.aaData.{intelligence,coding,agentic}[]  （2026-10 前，仅作兼容）
任一维度缺失只跳过该维度；全部缺失则视为抓取失败，退出码 1 且不覆盖旧快照。
"""

import json
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

API_URL = "https://openrouter.ai/api/frontend/v1/rankings/benchmarks"
ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT_JSON = ROOT / "snapshot.json"
INDEX_HTML = ROOT / "index.html"

# 展示顺序（与 index.html 的 DIM_ORDER 对齐）
DIM_ORDER = [
    "intelligence_index",
    "coding",
    "engineering_index",
    "cyber_index",
    "multilingual_index",
    "openness_index",
    "finance_and_accounting_index",
    "strategy_and_ops_index",
    "economics_index",
    "decision_index",
    "legal_index",
    "healthcare_and_medical_index",
]
TOP_N = 20
TZ = timezone(timedelta(hours=8))


def fetch(url):
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def shape_rows(rows, scale=1.0):
    """取 Top N，输出 [rank, name, org, score]。"""
    picked, total = [], 0
    for r in rows:
        if not isinstance(r, dict):
            continue
        score = r.get("score")
        if not isinstance(score, (int, float)) or isinstance(score, bool):
            continue
        total += 1
        if len(picked) >= TOP_N:
            continue
        slug = r.get("permaslug") or r.get("openrouter_slug") or r.get("heuristic_openrouter_slug") or r.get("uid") or ""
        org = slug.split("/")[0] if "/" in slug else (r.get("lab") or "unknown")
        name = r.get("aa_name") or r.get("display_name") or r.get("vals_model_label") or slug or "Unknown"
        picked.append([len(picked) + 1, name, org, round(score * scale, 1)])
    return picked, total


def build(payload):
    aa = (payload or {}).get("data", {}).get("aaData")
    if not isinstance(aa, dict):
        return None, None

    buckets = []
    indexes = aa.get("indexes")
    if isinstance(indexes, dict):
        for k, arr in indexes.items():
            if isinstance(arr, list) and arr:
                buckets.append((k, arr, 1.0))
    for k in ("intelligence", "coding", "agentic"):
        arr = aa.get(k)
        if isinstance(arr, list) and arr:
            buckets.append((k, arr, 1.0))
    cs = aa.get("codingSignal")
    if isinstance(cs, dict) and isinstance(cs.get("models"), list) and cs["models"]:
        buckets.append(("coding", cs["models"], 100.0 if cs.get("scale") == "fraction" else 1.0))

    data, counts = {}, {}
    for key, arr, scale in buckets:
        rows, total = shape_rows(arr, scale)
        if rows:
            data[key] = rows          # 后写入的覆盖先写入的（codingSignal 优先于旧 coding）
            counts[key] = total
    if not data:
        return None, None
    ordered = {k: data[k] for k in DIM_ORDER if k in data}
    ordered.update({k: v for k, v in data.items() if k not in ordered})   # 未来新增维度追加在后
    ordered_counts = {k: counts[k] for k in ordered}
    return ordered, ordered_counts


def js_const(name, value):
    return "const %s = %s;\n" % (name, json.dumps(value, ensure_ascii=False, separators=(",", ":")))


def patch_html(ts, counts, data):
    html = INDEX_HTML.read_text(encoding="utf-8")
    block = (
        "/* __SNAPSHOT_BEGIN__ */\n"
        + "const SNAPSHOT_TS = '%s';\n" % ts
        + js_const("FALLBACK_COUNTS", counts)
        + js_const("FALLBACK", data)
        + "/* __SNAPSHOT_END__ */"
    )
    new, n = re.subn(
        r"/\* __SNAPSHOT_BEGIN__ \*/.*?/\* __SNAPSHOT_END__ \*/",
        lambda _: block,
        html,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit("index.html 中未找到唯一的快照标记块，已跳过内嵌更新")
    INDEX_HTML.write_text(new, encoding="utf-8")
    return len(new)


def main():
    try:
        payload = fetch(API_URL)
    except Exception as e:                                  # noqa: BLE001
        print("抓取失败：%r" % e, file=sys.stderr)
        return 1

    data, counts = build(payload)
    if not data:
        print("payload 中没有可用维度，放弃写入（保留旧快照）", file=sys.stderr)
        return 1

    ts = datetime.now(TZ).strftime("%Y-%m-%d %H:%M")
    SNAPSHOT_JSON.write_text(
        json.dumps({"ts": ts, "counts": counts, "data": data}, ensure_ascii=False, indent=None, separators=(",", ":")),
        encoding="utf-8",
    )
    size = patch_html(ts, counts, data)
    print("快照已更新 %s · %d 个维度 · index.html %d bytes" % (ts, len(data), size))
    for k, rows in data.items():
        print("  %-36s %-42s %s (共 %d 款)" % (k, rows[0][1][:40], rows[0][3], counts[k]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
