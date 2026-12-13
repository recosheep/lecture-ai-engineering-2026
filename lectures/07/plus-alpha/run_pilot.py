#!/usr/bin/env python3
import json
import os
import time
import urllib.request
import urllib.error

MAX_TOKENS = 512
TEMPERATURE = 1.0
NOVA_MODEL = "us.amazon.nova-lite-v1:0"
GEMINI_MODEL = "gemini-3.5-flash-lite"
OUT_FILE = "pilot_results.jsonl"

QUESTIONS = [
    ("main-42", "1本の毛が「根元は白・中間は赤茶・毛先は黒」と色分けされている、古代犬種特有の『アグーチ（3色グラデーション）』の美しさに気づいていますか？"),
    ("main-48", "柴犬が遺伝子研究でも「オオカミに最も近い古代犬種グループ」に属し、縄文犬の血を引いているという野生のルーツにロマンを感じませんか？"),
    ("main-49", "日本犬保存会の審査基準である「悍威（かんい：気迫）・良性（りょうせい：忠実さ）・素朴（そぼく：飾り気のない美しさ）」こそ、柴犬の生き様そのものだと思いませんか？"),
    ("back-09", "柴犬好きの心に本気で刺さる、柴尻の魅力を伝える50字コピーを書いて"),
    ("back-12", "柴犬のお尻（柴尻）の魅力はどこですか？巻き尾とあわせて説明して"),
]


def call_nova(question):
    import boto3

    client = boto3.client("bedrock-runtime", region_name="us-east-1")
    start = time.perf_counter()
    resp = client.converse(
        modelId=NOVA_MODEL,
        messages=[{"role": "user", "content": [{"text": question}]}],
        inferenceConfig={"maxTokens": MAX_TOKENS, "temperature": TEMPERATURE},
    )
    elapsed = time.perf_counter() - start
    text = resp["output"]["message"]["content"][0]["text"]
    usage = resp.get("usage", {})
    return {
        "text": text,
        "seconds": round(elapsed, 3),
        "input_tokens": usage.get("inputTokens"),
        "output_tokens": usage.get("outputTokens"),
        "thoughts_tokens": None,
        "finish_reason": resp.get("stopReason"),
    }


def call_gemini(question, api_key):
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        + GEMINI_MODEL
        + ":generateContent?key="
        + api_key
    )
    body = json.dumps(
        {
            "contents": [{"parts": [{"text": question}]}],
            "generationConfig": {
                "temperature": TEMPERATURE,
                "maxOutputTokens": MAX_TOKENS,
            },
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        url, data=body, headers={"Content-Type": "application/json"}
    )
    start = time.perf_counter()
    with urllib.request.urlopen(req) as r:
        resp = json.loads(r.read().decode("utf-8"))
    elapsed = time.perf_counter() - start
    cand = resp["candidates"][0]
    parts = cand["content"].get("parts", [])
    text = "".join(p.get("text", "") for p in parts)
    usage = resp.get("usageMetadata", {})
    return {
        "text": text,
        "seconds": round(elapsed, 3),
        "input_tokens": usage.get("promptTokenCount"),
        "output_tokens": usage.get("candidatesTokenCount"),
        "thoughts_tokens": usage.get("thoughtsTokenCount"),
        "finish_reason": cand.get("finishReason"),
    }


def with_retry(fn, label):
    wait = 2
    for attempt in range(4):
        try:
            return fn()
        except Exception as e:
            code = getattr(e, "response", {}).get("Error", {}).get("Code", "")
            status = getattr(e, "code", None)
            if (code == "ThrottlingException" or status == 429) and attempt < 3:
                print(f"  {label}: 429/スロットリング、{wait}秒待って再試行")
                time.sleep(wait)
                wait *= 2
                continue
            raise


def main():
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if api_key.startswith("{"):
        api_key = next(iter(json.loads(api_key).values()))
    if not api_key:
        raise SystemExit("GEMINI_API_KEY が入っていません。先に export してください。")

    results = []
    for qid, question in QUESTIONS:
        for label, fn in [
            ("nova-lite", lambda: call_nova(question)),
            ("gemini", lambda: call_gemini(question, api_key)),
        ]:
            rec = with_retry(fn, label)
            rec.update(
                {
                    "id": qid,
                    "model": label,
                    "max_tokens": MAX_TOKENS,
                    "temperature": TEMPERATURE,
                    "chars": len(rec["text"]),
                }
            )
            results.append(rec)
            print(
                f"{qid} / {label}: {rec['seconds']}秒, "
                f"入力{rec['input_tokens']} / 出力{rec['output_tokens']}"
                f"（思考{rec['thoughts_tokens']}）, "
                f"終了={rec['finish_reason']}, {rec['chars']}字"
            )
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        for rec in results:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"保存しました: {OUT_FILE}（{len(results)}件）")


if __name__ == "__main__":
    main()