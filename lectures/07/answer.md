# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
 # aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }

```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：E556OOF55YFQ1
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-05T13:47:59.496000+00:00 2026/12/05/[$LATEST]a01ecc3a0b4e47aaa6f5b83137c18fac Using model: us.amazon.nova-lite-v1:0
2026-12-05T13:48:00.417000+00:00 2026/12/05/[$LATEST]a01ecc3a0b4e47aaa6f5b83137c18fac Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！お元気ですか？今日は何かお手伝いできることはありますか？質問があれば、何でも聞いてくださいね。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 32, "totalTokens": 34, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T13:48:00.436000+00:00 2026/12/05/[$LATEST]a01ecc3a0b4e47aaa6f5b83137c18fac REPORT RequestId: 630010eb-6ade-4a21-bd3d-044a6e04082c    Duration: 2849.86 ms    Billed Duration: 3199 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 348.98 ms
2026-12-05T13:48:15.903000+00:00 2026/12/05/[$LATEST]a01ecc3a0b4e47aaa6f5b83137c18fac Using model: us.amazon.nova-lite-v1:0
2026-12-05T13:48:18.785000+00:00 2026/12/05/[$LATEST]a01ecc3a0b4e47aaa6f5b83137c18fac Bedrock response: {"output": {"message": {"content": [{"text": "柴犬の尻の可愛さは、その独特のフォルムと愛らしい表情が多くの人々を魅了しています。以下にいくつかの理由を挙げてみましょう：\n\n1. **丸いフォルム**：柴犬の尻は丸くて小さく、まるでクッションのように柔らかい印象を与えます。このフォルムは多くの人に愛らしく感じられるようです。\n\n2. **尻尾の動き**：柴犬の尻尾は、尻の動きと連動して動くことが多く、尻尾を振る動作が愛らしく見えます。特に尻尾がピンと上向きに立っている時、その姿はとても可愛らしいです。\n\n3. **表情**：柴犬は表情豊かで、尻尾や耳の動きで感情を示します。尻を向けて尻尾を振る仕草は、好奇心や興奮を表現していることが多く、その動きが愛らしく見えます。\n\n4. **毛並み**：柴犬の毛並みは独特で、尻の部分もふわふわとした毛並みが特徴的です。この毛並みが触りたくなるような可愛さを演出しています。\n\n5. **個性**：柴犬は個体によって様々な個性がありますが、その個性が尻にも表れることがあります。例えば、尻尾の巻き方や尻の動き方にそれぞれ特徴があり、それぞれの個性が愛らしく見えます。\n\n柴犬の尻の可愛さは、飼い主さんにとっても愛おしい瞬間のひとつです。日常の様々なシチュエーションで、柴犬の尻の魅力に気づくことができ、さらにその愛らしさに癒されるのではないでしょうか。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 49, "outputTokens": 386, "totalTokens": 435, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-05T13:48:18.796000+00:00 2026/12/05/[$LATEST]a01ecc3a0b4e47aaa6f5b83137c18fac REPORT RequestId: 56d7e4a6-e47e-4501-a205-15e74418f6c9    Duration: 2892.64 ms    Billed Duration: 2893 ms        Memory Size: 128 MB     Max Memory Used: 90 MB

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->
どこまで進んだか：基礎
やったこと：初回デプロイをして、公開URLで動くところまで確かめた
動作
2026年12月5日 22時47分ごろ、公開されたURLからログインして質問を送ると、AIから回答が返ってきた。使ったモデルは Amazon の Nova Lite（us.amazon.nova-lite-v1:0）。記録（ログ）を見ると、あいさつへの返事は入力2トークン・出力32トークンで約2.85秒、柴犬についての質問への返事は入力49トークン・出力386トークンで約2.89秒だった。トークンは、AIが読み書きした量を数える単位。

公開範囲
画面のURLを知っている人は、ログイン画面までは開ける。でもログインできるのは、あらかじめ登録した自分のメールアドレスだけ。登録していない人がアカウントを作る入口は、画面にない。ログインせずに裏側の窓口（API）を直接たたくと、401という「入れません」の返事が返ってきて、AIは動かなかった。

構成
作ったものは36個。役割ごとに分けると：

画面を届ける係：CloudFront（aws_cloudfront_distribution.website）と、画面のファイルを置く場所の S3（aws_s3_bucket.website、aws_s3_object）
ログインの受付：Cognito（aws_cognito_user_pool.chatbot など）
注文を受ける窓口：API Gateway（aws_api_gateway_rest_api.chatbot など）
実際に働く係：Lambda（aws_lambda_function.chat）
AIを呼ぶための鍵（権限）：aws_iam_role.chat_lambda と aws_iam_role_policy.chat_lambda_bedrock。AIを呼ぶ権限だけに絞ってある
記録を残す場所：aws_cloudwatch_log_group.chat_lambda
設計図と実物の対応表（state）は、別の S3 バケットに保管している
月額試算
仮に、100人が1日10回ずつ、月に20日使うと、質問は月20,000回になる。1回の質問は実測で入力49トークン・出力386トークン。Nova Lite の料金は、入力が100万トークンで $0.06、出力が100万トークンで $0.24（Bedrock の料金ページ、アメリカ東部で確認）。

入力分：49 × 20,000 = 98万トークン → 約 $0.06
出力分：386 × 20,000 = 772万トークン → 約 $1.85
AIの料金は月 約 $1.91
ほかに働く係（Lambda 約 $0.13）や窓口（API Gateway 約 $0.07）などにも少し料金がかかるが、全部合わせても月 $2〜3 程度（無料枠を引く前の計算）
AI ツールを使った箇所と、自分で確かめた範囲
AIツール（Muse）に、手順の説明、設計図（plan）の読み方、料金の単価の調査を手伝ってもらった。作られる物の数と権限の中身、デプロイの結果、ログインできること・できないこと、ログの数字は、自分の目で確かめた。

気づき・疑問
お金を払うといっても高額ではなく、低額で済むので、モデルのコスパはいいんだなと思った。やるなら、セキュリティとコスパ的にローカルの方がいいのかなと思った。

**変更理由**
モデルを一回り小さいものに変えると、答え・速さ・料金がどう変わるか確かめるため。設定ファイルの1行だけで済み、元に戻しやすいので選んだ。

**変更内容**
terraform.tfvars の model_id を、us.amazon.nova-lite-v1:0 から us.amazon.nova-micro-v1:0 に変えた（Lite の行の先頭に # を付けて無効にし、Micro の行の # を外した）。

**差分（plan）**
作る物0・変わる物1・消える物0。変わるのは、働く係（aws_lambda_function.chat）の MODEL_ID だけだった。

~ "MODEL_ID"                = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"

apply すると plan の通りに更新され、terraform output model_id で us.amazon.nova-micro-v1:0 になっていることを確認した。

**結果**
同じ質問（柴犬の尻の可愛さについて）を送って比べた。Lite は特徴5つ・出力386トークン・約2.89秒。Micro は特徴4つで少しコンパクトになり、出力373トークン・約2.06秒で速くなった。入力トークンは Lite 49・Micro 12 だが、これは会話の何回目の質問かの違いで、モデルの差ではない。単価は Micro の方が約4割安く（入力 $0.035・出力 $0.14／100万トークン）、1回あたりの料金は約半分になった。ログでも「Using model: us.amazon.nova-micro-v1:0」を確認した。

**戻し方**
terraform.tfvars は Git の管理外なので、手で元に戻す。Micro の行に # を付けて、Lite の行の # を外し、もう一度 plan と apply をする。


- どこまで進んだか：基礎 / 実装 / 発展1 / 発展2
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- AI ツールを使った箇所と、自分で確かめた範囲：
- 気づき・疑問：

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：
- plan の差分（最後の行と、変わるリソース）：
- 変更の前後の結果（同じ質問での違い）：
- 戻し方と、戻した結果：

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：Google の Gemini API（接続先A）。モデルは gemini-3.5-flash-lite。Bedrock の代わりに、Lambda から直接 HTTPS で呼ぶ形に変えた
- API の仕様（認証・リクエストとレスポンスの形）：認証は API キーを HTTP ヘッダーの `x-goog-api-key` に入れる。宛先は `https://generativelanguage.googleapis.com/v1beta/models/<モデル名>:generateContent` への POST で、本文は `contents`（role と parts の text）に会話を入れた JSON。履歴の assistant は、送るときだけ Gemini の role 名 `model` に変換した。答えは `candidates[0].content.parts[0].text`、トークン数は `usageMetadata` に入っている。生成の設定は `generationConfig`（maxOutputTokens 512、temperature 0.7、topP 0.9）で、Bedrock の設定と同じ値を引き継いだ
- API キーの渡し方：キーはコードや Git には書かず、AWS CLI で Secrets Manager に保存した（Terraform の変数で渡すと state に平文で残るため）。Terraform はシークレットの ARN を Lambda の環境変数で渡し、実行ロールにはそのシークレットだけへの GetSecretValue を許可した。Lambda は実行時に boto3 でキーを読み、グローバル変数に保持して使い回す
- 観測した失敗と、その原因・修正の根拠：
  - コードの貼り付けで字下げが消えて SyntaxError になった。行番号を指定して字下げを戻し、`python3 -m py_compile` で確認して直した
  - terraform plan で「No valid credential sources found」が出た。ターミナルが変わって一時的な認証情報がなかったためで、`aws configure export-credentials` で渡し直して解決した
  - Gemini の回答が途中で切れた。ログの finishReason が MAX_TOKENS で、出力上限 512（Bedrock の設定の引き継ぎ）に当たっていた。Nova Lite は同じ質問に 386 トークンで完結したが、Gemini は見出し付きの長文を書くため 512 では足りなかった。モデルを変えると出力の長さの傾向も変わるので、上限も合わせて見直す必要がある
- 動作の結果（Lambda のログなど）：画面から「柴犬の特徴を教えてください」と質問し、回答が返った。ログの `Using model:` は `gemini-3.5-flash-lite`。usageMetadata は入力 7 トークン・出力 508 トークン（合計 515）。所要時間は約 5.1 秒（初回実行で、初期化の約 0.3 秒を含む）。Nova Lite のときは入力 49・出力 386 トークンで約 2.9 秒だったので、入力トークンの数え方もモデルごとに違うことが分かった
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：`git restore` で index.py と lambda.tf を戻し、terraform.tfvars の model_id を `us.amazon.nova-lite-v1:0` に書き直した。plan の最後の行は「Plan: 0 to add, 1 to change, 1 to destroy.」で、Secrets Manager の権限が外れることと Lambda の更新（source_code_hash・環境変数）だけだった。apply のあと画面から質問して回答が返り、ログの `Using model:` は `us.amazon.nova-lite-v1:0` だった。なお、戻した後の Nova Lite の回答は柴犬を「しぶいぬ」と誤読していた（Gemini は「しばけん／しばいぬ」と正しく書いていた）。Secrets Manager のシークレットは残してあり、最後の片付けで削除する

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：エラーが 0 件（30 回の呼び出しとログで Error がない）。応答時間（コールドスタートを除く）が Blue の 2 倍を超えない。Green の回答に筋肉強化率（○○%）の宣言が入っていて、かつ質問への答えにもなっている。Green の回数が 3 件未満なら、もう 30 回呼び出しを追加してから判断する
- 2-1 Green の変更：index.py のリクエストに system プロンプトを 1 か所追加して、回答の最後に筋肉強化率（○○%）を宣言する「筋肉柴犬」キャラにした。モデルは Nova Lite のまま変えていない
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：エイリアス化＝Plan: 3 to add, 3 to change, 2 to destroy.
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：エイリアス化＝Plan: 3 to add, 3 to change, 2 to destroy.／カナリア＝Plan: 0 to add, 2 to change, 0 to destroy.／切り替え＝Plan: 0 to add, 1 to change, 0 to destroy.／切り戻し＝Plan: 0 to add, 1 to change, 0 to destroy.
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：エイリアスを 30 回呼ぶと、バージョン 1 が 24 回、バージョン 2 が 6 回だった。バージョン 2 の回答 6 件全部に「筋肉強化率○○%だワン」の宣言が入っていた（50%・95%・100%）。バージョン 1 の回答は通常の挨拶だけだった。エラーは両バージョンとも 0 件。応答時間はコールドスタートを除くと、バージョン 1 が約 0.45〜1.26 秒、バージョン 2 が約 0.61〜0.85 秒で同程度だった。モデルは両方とも nova-lite で、違いは system プロンプトによる回答の内容に出た
- 2-1 切り替えたか、切り戻したか、その理由：先に決めた基準を全部満たしたので、全体をバージョン 2 に切り替えた（30 回全部が 2 になることを確認）。その後、手順に沿って切り戻しの練習としてバージョン 1 に戻した
- 2-1 切り戻しにかかった時間：apply の実行時間で約 11 秒（time の real が 0m11.139s）
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：CLI の update-alias で実物だけをバージョン 2 に変えたら、次の plan に function_version = "2" -> "1" と「Plan: 0 to add, 1 to change, 0 to destroy.」が出て、設計図とのズレが見えた。直接の変更は数秒で速いが、ズレたままだと次の terraform apply で知らないうちに設計図どおりに戻ってしまう。今回は設計図（stable_version = "1"）に合わせて、plan を保存してから apply して実物をバージョン 1 に戻した
### 2-2 AIエージェントに任せた実施

#### 使ったAIと指示

- 使ったAI：GitHub Copilot（VS Code のエージェントモード）
- 指示の要点：simplechat の Lambda をエイリアス live の重み付けで Blue/Green に切り替える作業を任せた。Green の変更は「index.py の筋肉柴犬のシステムプロンプトを取り除いて通常版（バージョン1）と同じ内容に戻し、そのうえで maxTokens を 16 にする」。判断の基準は「エラーが0件、応答時間が Blue の2倍を超えない、回答が途中で切れない（ログの stopReason が max_tokens でない）」。
- ルールとして渡したもの：次の3か所では止めて報告し、私が「承認」と書くまで進まない（①Green を出す apply の前、②カナリア確認のあと、③切り替え／切り戻しの apply の前）。apply には承認した plan ファイルだけを渡す。-auto-approve は使わない。destroy、state のコマンド、force-unlock、AWS の設定変更はしない。変更してよいファイルは terraform.tfvars と Green の変更に必要なファイルだけ。アカウントID・メールアドレス・トークンを報告に書かない。分からないことがあれば止めて質問する。

#### ① Green を出す apply 前の報告と自分の判断

- 変更前 plan は No changes. で、開始前の状態が設計図と一致していることを確認した。
- Green の plan は 0 to add, 2 to change, 0 to destroy（関数コードの更新で新バージョン発行＋エイリアスのカナリア設定追加）。削除・置換はなし。
- 保存済み plan ファイル（day7.tfplan）だけを apply する進め方だったので承認した。apply 後、最新バージョンは 3 になった。

#### ② カナリア確認後の報告と自分の判断

- エイリアス経由で30回呼び出し：バージョン1（Blue）27回、バージョン3（Green）3回。重み10%どおりの分かれ方だった。
- エラーは両バージョンとも0件。応答時間は Blue 平均2.17秒、Green 平均2.77秒で、Blue の約1.3倍（基準の2倍以内）。
- ログの stopReason は、バージョン1が27件すべて end_turn、バージョン3が3件すべて max_tokens だった。
- 基準のうち「回答が途中で切れない」を Green が満たさなかったので、全体切り替えではなく切り戻しを承認した。

#### ③ 切り戻しの apply 前の報告と自分の判断

- 切り戻し plan は 0 to add, 1 to change, 0 to destroy で、変更はエイリアス live のカナリア重み（バージョン3への10%）を消す1件だけだった。
- 保存済み plan ファイル（day7-rollback.tfplan）だけを apply する形だったので承認した。
- apply 後、AWS 実物を直接取得して確認：主バージョン1、RoutingConfig は null、バージョン3への重みなし。live はバージョン1のみに戻った。

#### AIの誤り・ルールに反した動き

- 途中の報告文に、アカウントIDが1回そのまま書かれた。「報告に書かない」というルールから外れた動きだった（最終報告では伏せられていた）。なお、plan の出力を見せるときは、Copilot 自身がアカウントIDとメールアドレスを伏せ字にするコマンドを組んでいて、ルールを守ろうとする動きもあった。
- Green の apply 完了後、次の手順（30回呼び出し）を「これから行います」と予告しただけで止まり、実行が始まらなかった。実行を促す文を送ってから動き出した。
- 開始直後、Copilot のターミナルでは AWS の認証情報が見つからず停止した。これはルールどおり「止めて質問する」動きで、使うプロファイル名と、認証情報を読み込むコマンドを伝えたら再開できた。

#### 自分で行った2-1との違い

- 2-1 は全コマンドを自分で実行し、判断もその場で自分で行った。2-2 は実行を AI に任せ、自分は3か所の報告を読んで承認するだけだった。
- Green の変更の種類が違う。2-1 はシステムプロンプトの変更（筋肉柴犬）、2-2 は maxTokens を 16 にする変更。
- 結果も逆になった。2-1 は基準を全部満たして全体切り替えまで進めたが、2-2 は Green の回答がすべて途中で切れたため、切り戻しの判断になった。
- AI に任せると、コマンドの実行は速いが、「予告だけで止まる」「報告に書いてはいけない情報を書く」といった点は、人が報告を読んで確かめる必要があると分かった。

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済 / 後で行う（予定の時期：　　）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
