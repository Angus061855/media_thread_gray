"""Best-effort notification; never change publishing outcome or retry a post."""
import os
import requests


def send_telegram(message):
    token = os.environ.get("TELEGRAM_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        print("⚠️ Telegram 通知未送達：缺少設定；不改變發文結果、不重發文章")
        return False
    try:
        response = requests.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            data={"chat_id": chat_id, "text": message}, timeout=30,
        )
        response.raise_for_status()
        if response.json().get("ok") is not True:
            print("⚠️ Telegram 通知未送達：服務拒絕；不改變發文結果、不重發文章")
            return False
    except (requests.RequestException, ValueError) as error:
        # Do not print exception URLs: they may contain the bot token.
        print(f"⚠️ Telegram 通知未送達：{type(error).__name__}；不改變發文結果、不重發文章")
        return False
    return True
