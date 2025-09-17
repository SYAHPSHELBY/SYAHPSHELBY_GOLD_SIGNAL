from flask import Flask

# Flaskアプリケーションを作成します
app = Flask(__name__)

# HTML, CSS, JavaScriptを1つの文字列にまとめます
# """ から """ の間に、先ほどの3つのファイルの内容を埋め込んでいます
HTML_CONTENT = """
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Link Collection</title>
    <style>
        /* ここからCSS */
        body {
            margin: 0;
            font-family: "Helvetica Neue", Arial, "Hiragino Kaku Gothic ProN", "Hiragino Sans", Meiryo, sans-serif;
            background-color: #121212;
            color: #ffffff;
            display: flex;
            justify-content: center;
            padding-top: 50px;
        }
        .container {
            max-width: 500px;
            width: 90%;
            text-align: center;
        }
        .message-box {
            background-color: #1e1e1e;
            border: 1px solid #333;
            padding: 25px;
            border-radius: 12px;
            margin-bottom: 25px;
            font-size: 16px;
            line-height: 1.6;
        }
        .link-button {
            display: flex;
            align-items: center;
            background-color: #007bff;
            color: white;
            padding: 18px 25px;
            margin-bottom: 15px;
            border-radius: 10px;
            text-decoration: none;
            font-weight: bold;
            font-size: 18px;
            transition: transform 0.2s ease;
        }
        .link-button:hover {
            transform: scale(1.03);
        }
        .step-number {
            background-color: rgba(255, 255, 255, 0.15);
            border-radius: 50%;
            width: 30px;
            height: 30px;
            display: flex;
            justify-content: center;
            align-items: center;
            margin-right: 20px;
        }
        .hidden {
            display: none;
        }
        /* ここまでCSS */
    </style>
</head>
<body>
    <div class="container">
        <div class="message-box">
            <p>
                ご訪問ありがとうございます！<br>
                以下の手順でグループにご案内します。
            </p>
        </div>
        <div id="links-area" class="hidden">
            <a href="https://clicks.affstrack.com/c?c=1093827&l=ja&p=1" target="_blank" class="link-button">
                <span class="step-number">1</span>
                XMの口座を開設する
            </a>
            <a href="https://t.me/shelbytrader_technichal" target="_blank" class="link-button">
                <span class="step-number">2</span>
                口座開設後に連絡する
            </a>
            </div>
    </div>
    <script>
        // ここからJavaScript
        document.addEventListener('DOMContentLoaded', function() {
            const linksArea = document.getElementById('links-area');
            setTimeout(function() {
                linksArea.classList.remove('hidden');
            }, 1500); // 1.5秒後に表示
        });
        // ここまでJavaScript
    </script>
</body>
</html>
"""

# Webサイトのトップページ（'/'）にアクセスが来た時の処理
@app.route('/')
def index():
    # 上で作成したHTMLコンテンツをブラウザに返す
    return HTML_CONTENT

# このスクリプトが実行されたときにWebサーバーを起動する
if __name__ == '__main__':
    # 誰でもアクセスできるように host='0.0.0.0' を設定
    app.run(host='0.0.0.0', port=5000)