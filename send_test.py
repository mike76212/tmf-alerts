import os
import json
import urllib.request

token = os.environ["TG_TOKEN"]
chat_id = os.environ["TG_CHAT_ID"]
text = (
    "🧪 測試訊息 — 阿財微台提示\n"
    "這是台指專用機器人的測試訊息，收到代表整條路通了。\n"
    "規格：微台、日夜盤、15 分 K，趨勢跟隨兩種訊號（Donchian 突破、EMA 回踩）。\n"
    "只提醒、不自動下單。正式訊號要等元大 SPARK API 開通後才會開始。"
)
data = json.dumps({"chat_id": chat_id, "text": text}).encode("utf-8")
req = urllib.request.Request(
    f"https://api.telegram.org/bot{token}/sendMessage",
    data=data,
    headers={"Content-Type": "application/json"},
)
with urllib.request.urlopen(req, timeout=30) as resp:
    print(resp.status)
    print(resp.read().decode("utf-8")[:200])
