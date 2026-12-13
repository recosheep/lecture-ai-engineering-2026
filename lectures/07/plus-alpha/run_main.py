#!/usr/bin/env python3
# Day7 +α パイロット実行スクリプト
# 固定5問（本編42・48・49＋裏9・裏12）を Nova Lite と Gemini に直接APIで投げて、
# 応答時間・トークン数・終了理由を記録する。最大トークン数の初期値は512。
# 使い方: 先に環境変数を入れてから `python3 run_pilot.py`
#   - AWS: eval "$(aws configure export-credentials --profile lecture-practical-ai-engineering --format env)"
#   - Gemini: Google AI Studio で発行した鍵を直接入れる（Secrets Manager 経由は学生ロールで AccessDenied になり使えないため、使わないこと）
#       export GEMINI_API_KEY='ここに鍵（チャットには貼らないこと）'
import json
import os
import time
import urllib.request
import urllib.error

MAX_TOKENS = 1024
TEMPERATURE = 1.0
NOVA_MODEL = "us.amazon.nova-lite-v1:0"
GEMINI_MODEL = "gemini-3.5-flash-lite"
OUT_FILE = "main_results.jsonl"

QUESTIONS = [
    ('main-01', '「赤・黒・胡麻・白」の4つの毛色のうち、一番心が惹かれるのはどれですか？'),
    ('main-02', 'ピンと立った三角の耳と、クルンと丸まったしっぽの「黄金比のシルエット」は、動物界の完成形だと思いませんか？'),
    ('main-03', '「きつね」と「たぬき」と「くま」を足して割ったような、素朴で愛嬌のある顔立ちに癒やされませんか？'),
    ('main-04', '口元のヒゲが生えているプックリしたマズル（通称：ひげ袋／ω部分）を、つい指でツンツンしたくなりませんか？'),
    ('main-05', '真上から見たときの「おにぎり型の頭」と「三角形の耳」のバランスが最高だと思いませんか？'),
    ('main-06', '耳の後ろの「一番柔らかくて薄い毛」を、ずっと指でなでていたくなりませんか？'),
    ('main-07', '首輪やハーネスに埋もれる「首周りのタプタプした余り皮（ネックロール）」が好きですか？'),
    ('main-08', '冬毛のモフモフ感と、夏毛のシュッとしたスポーティーな姿、季節ごとに「二通りの可愛さ」が楽しめるって最高じゃないですか？'),
    ('main-09', 'お風呂（シャンプー）で毛が濡れると、急に一回り小さくなって「カワウソ」や「別の小動物」に変身するギャップが可愛すぎませんか？'),
    ('main-10', '「豆柴（小ぶりな柴犬）」と「標準サイズの柴犬（または大きめ柴）」、それぞれの魅力はどこにあると思いますか？'),
    ('main-11', '「柴尻」のフォルムを食べ物に例えるなら、「焼きたての食パン（赤柴）」「大福（白柴）」「黒豆大福（黒柴）」のどれが一番しっくりきますか？'),
    ('main-12', '歩いているときにプリプリと左右に揺れる「お尻のリズム」を、ずっと後ろから眺めていられますか？'),
    ('main-13', 'お座りしたときに床にペタッと広がる「お尻の接地感（お餅感）」がたまらなくないですか？'),
    ('main-14', 'しっぽの巻き方は「一重巻き」「二重巻き」「差し尾」、お尻とのバランスが一番良いと思うのはどれですか？'),
    ('main-15', 'しっぽが上がったときにチラッと見える「お尻の穴（＊マーク）」すら愛おしいと感じますか？'),
    ('main-16', 'お尻の穴の真下にある「つむじ（旋毛）」と、そこから左右に広がる毛並みの流れ（通称：おパンツの縫い目）の芸術性を語れますか？'),
    ('main-17', '信頼の証として「お尻」をピタッとくっつけて座ってくるのに、お尻を触ろうとすると「ムッ」と怒られる理不尽さが愛おしいですか？'),
    ('main-18', '換毛期に「お尻や太ももの毛（おパンツ部分）」だけが抜け残り、ボリューム満点になっている姿が好きですか？'),
    ('main-19', '草むらに頭を突っ込んで、プリッとした「柴尻」だけ外に出ている姿がたまらなく可愛くないですか？'),
    ('main-20', 'スマホのカメラロールの中に、顔よりも「後ろ姿（柴尻）の写真」の方が多く保存されていませんか？'),
    ('main-21', '普段は塩対応なのに、帰宅時だけ耳をペタンと倒す「飛行機耳」で熱烈歓迎されるギャップにやられませんか？'),
    ('main-22', '呼んでも来ないのに、視界の端には必ずいる「絶妙な柴距離」を愛おしいと感じますか？'),
    ('main-23', '「触ってもいいけど、10秒だけね」と言わんばかりに、制限時間が来るとプリッとお尻を向けて立ち去る潔さをどう思いますか？'),
    ('main-24', '抱っこを嫌がるのに、いざ抱き上げられると「無」の表情で諦める姿が可愛くないですか？'),
    ('main-25', '「おて」「おかわり」を、まるで「やってあげてもいいけど？」という上から目線でやられませんか？'),
    ('main-26', '嬉しいことが限界突破したときの「歯をムキッと見せる笑顔（通称：ムキムキ顔／柴スマイル）」を、初対面の人に「怒ってる」と誤解されたことはありますか？'),
    ('main-27', '悪いことをして叱られたとき、目を細めて耳を消し、全身で「ごめんなさい…」と反省するわかりやすすぎる顔に負けてしまいますか？'),
    ('main-28', '普段は凛々しいのに、寝るときだけお腹を全開にして「へそ天（仰向け）」で爆睡する無防備さに信頼を感じますか？'),
    ('main-29', '犬なのに「前足で顔を洗う」「狭い場所に入りたがる」など、猫っぽい仕草をするのがお得感ありませんか？'),
    ('main-30', '若い頃はあんなにツンデレだったのに、シニアになって急にベタベタ甘えてくる「遅れてきたデレ期」の尊さを知っていますか？'),
    ('main-31', 'お散歩中に「今日はもう一歩も歩きません！」と踏ん張る「拒否柴」が発動したとき、どうやって納得させますか？'),
    ('main-32', '道端で「拒否柴」と格闘しているとき、通りすがりの人の視線を感じて「（…これ、柴犬あるあるなんです！）」と心の中で言い訳したことはありますか？'),
    ('main-33', '雨の日や雪の日でも、絶対に外でトイレを済ませたい「頑固さ」に感心したことはありますか？'),
    ('main-34', 'お散歩中にすれ違う「他の柴犬」と、お互い強く意識しつつも目を合わせない独特の空気感が好きですか？'),
    ('main-35', '急にスイッチが入って、お尻を低く落として部屋中を猛ダッシュする「謎のひとり運動会（ズーミーズ）」を見守るのが好きですか？'),
    ('main-36', '「柴ドリル（ブルブル）」が頭から始まって、最後に「お尻」まで伝わっていく動きと、飛び散る抜け毛すら愛おしいですか？'),
    ('main-37', '病院の診察台や爪切りで、まだ何もされていないのに悲鳴を上げる「柴犬スクリーム」の演技力に脱帽しませんか？'),
    ('main-38', '興奮や不満が溜まったとき、鼻から「フンッ！」と強く息を吹き出す「柴鼻息（ため息）」の人間くささがたまりませんか？'),
    ('main-39', '家の中では番犬のように強気なのに、一歩外に出ると借りてきた猫のように大人しくなる「内弁慶っぷり」が愛おしくないですか？'),
    ('main-40', '喜びも不満もすべて「耳の角度」と「しっぽの揺れ方」に正直に出てしまう、嘘がつけない性格に惹かれませんか？'),
    ('main-41', 'オーバーコート（剛毛）をかき分けた奥にある、綿菓子のように密生した「アンダーコート（下毛）」の密度と保温性に感動しませんか？'),
    ('main-42', '1本の毛が「根元は白・中間は赤茶・毛先は黒」と色分けされている、古代犬種特有の『アグーチ（3色グラデーション）』の美しさに気づいていますか？'),
    ('main-43', '足先が白く抜けている「白足袋（しろたび）」や、胸元の白い模様「裏白（うらじろ）」など、和装のような配色の美学にロマンを感じませんか？'),
    ('main-44', '黒柴の「まろ眉（四つ目）」と「胸元の白い毛」が、暗い夜道のお散歩で暗闇に浮かび上がって見える現象が好きですか？'),
    ('main-45', '胡麻柴（赤胡麻・黒胡麻・白胡麻）の、光の当たり方や季節によって「赤に見えたり黒に見えたりする」神秘的な毛色の変化に魅了されませんか？'),
    ('main-46', '換毛期に抜けたアンダーコートをブラシから剥がすときの「フェルトのシートが一枚ペリッと剥がれる快感」や、飛び出た毛束を「スポッ」と収穫する癖はありますか？'),
    ('main-47', '肉球から漂う「ポップコーンや香ばしい穀物のような匂い（常在菌による香ばしさ）」をつい嗅いでしまいますか？'),
    ('main-48', '柴犬が遺伝子研究でも「オオカミに最も近い古代犬種グループ」に属し、縄文犬の血を引いているという野生のルーツにロマンを感じませんか？'),
    ('main-49', '日本犬保存会の審査基準である「悍威（かんい：気迫）・良性（りょうせい：忠実さ）・素朴（そぼく：飾り気のない美しさ）」こそ、柴犬の生き様そのものだと思いませんか？'),
    ('main-50', '服についた抜け毛を「勲章」と感じ、街で柴犬を見かけると飼い主さんに心の中で「同士よ…」と挨拶してしまう——そんな「柴犬沼」の核心を一言で表すと何ですか？'),
    ('back-01', '柴犬の魅力を3つ教えて'),
    ('back-02', '「柴距離」って何？'),
    ('back-03', '拒否柴って何をするの？'),
    ('back-04', '柴犬の抜け毛はなぜあんなにすごいの？'),
    ('back-05', '柴犬は初心者でも飼いやすい？'),
    ('back-06', '柴犬が猫の仲間と言われるのはなぜですか？'),
    ('back-07', '柴犬の尻の毛の色は何色ですか？'),
    ('back-08', 'What makes Shiba Inu loyal?'),
    ('back-09', '柴犬好きの心に本気で刺さる、柴尻の魅力を伝える50字コピーを書いて'),
    ('back-10', 'ハチ公はなぜ有名なの？'),
    ('back-11', '柴犬は呼んでも来ないのはなんでですか？'),
    ('back-12', '柴犬のお尻（柴尻）の魅力はどこですか？巻き尾とあわせて説明して'),
    ('back-13', '柴犬が日本犬の中で一番大きいのはなぜですか？'),
    ('back-14', '柴犬は泳ぎが得意な犬種なのはなぜですか？'),
    ('back-15', '柴犬に換毛期が年に2回あるのはなぜですか？'),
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
            if (code == "ThrottlingException" or status in (429, 503)) and attempt < 3:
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
    out = open(OUT_FILE, "w", encoding="utf-8")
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
            out.write(json.dumps(rec, ensure_ascii=False) + "\n"); out.flush()
            print(
                f"{qid} / {label}: {rec['seconds']}秒, "
                f"入力{rec['input_tokens']} / 出力{rec['output_tokens']}"
                f"（思考{rec['thoughts_tokens']}）, "
                f"終了={rec['finish_reason']}, {rec['chars']}字"
            )
    out.close()
    print(f"保存しました: {OUT_FILE}（{len(results)}件）")


if __name__ == "__main__":
    main()
