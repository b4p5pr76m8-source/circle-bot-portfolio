import os

from flask import Flask, abort, request
from linebot.v3 import WebhookHandler
from linebot.v3.exceptions import InvalidSignatureError

app = Flask(__name__)

channel_secret = os.getenv("LINE_CHANNEL_SECRET")
if not channel_secret:
    raise RuntimeError("環境変数 LINE_CHANNEL_SECRET を設定してください")

handler = WebhookHandler(channel_secret)


@app.route("/callback", methods=["POST"])
def callback():
    """LINEから届いた通知かを確認してから処理します。"""
    signature = request.headers.get("X-Line-Signature")
    if signature is None:
        abort(400)

    body = request.get_data(as_text=True)

    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)

    return "OK"
