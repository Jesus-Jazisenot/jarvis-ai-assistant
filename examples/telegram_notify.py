"""
Telegram notifications for JARVIS.

Lets the assistant reach the user on their phone — "act on your own, ping me only
when it matters." Free: uses a Telegram bot (created via @BotFather).

Setup (one time):
  1. In Telegram, talk to @BotFather -> /newbot -> copy the token.
  2. Save it as the `telegram_bot_token` setting.
  3. Send any message to your new bot in Telegram.
  4. Call detect_chat_id() once (auto-fills telegram_chat_id).
  5. Done — the assistant can now message you.

Note: `get_setting` / `set_setting` read/write the app's settings store
(SQLite in the full project). Secrets are never hardcoded.
"""
import logging
import httpx

# In the full project these come from the app's async settings store:
#   from backend.database.db import get_setting, set_setting

logger = logging.getLogger(__name__)

_API = "https://api.telegram.org/bot{token}/{method}"


async def send_telegram(text: str) -> bool:
    """Send a message to the user's Telegram. No-op if not configured."""
    token = await get_setting("telegram_bot_token", "")
    chat_id = await get_setting("telegram_chat_id", "")
    if (await get_setting("notify_enabled", "true")).strip().lower() != "true":
        return False
    if not token or not chat_id:
        logger.info("[Telegram] Skipped — not configured")
        return False

    try:
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.post(
                _API.format(token=token, method="sendMessage"),
                json={"chat_id": chat_id, "text": text[:4000], "parse_mode": "HTML"},
            )
        ok = resp.status_code == 200 and resp.json().get("ok", False)
        if not ok:
            logger.warning(f"[Telegram] send failed: {resp.status_code} {resp.text[:200]}")
        return ok
    except Exception as e:
        logger.error(f"[Telegram] send error: {e}")
        return False


async def detect_chat_id() -> dict:
    """
    Read the bot's recent updates and auto-save the chat_id of whoever last
    messaged it. Returns {"success", "message"}.
    """
    token = await get_setting("telegram_bot_token", "")
    if not token:
        return {"success": False, "message": "Missing telegram_bot_token. Create it with @BotFather first."}

    try:
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.get(_API.format(token=token, method="getUpdates"))
        data = resp.json()
        updates = data.get("result", [])
        if not updates:
            return {"success": False, "message": "No messages yet. Send your bot a message and try again."}

        # Take the chat id from the most recent message.
        for upd in reversed(updates):
            msg = upd.get("message") or upd.get("edited_message") or {}
            chat = msg.get("chat", {})
            if chat.get("id"):
                chat_id = str(chat["id"])
                await set_setting("telegram_chat_id", chat_id)
                name = chat.get("first_name", "") or chat.get("title", "")
                return {"success": True, "message": f"Chat detected and saved (id={chat_id}, {name})."}
        return {"success": False, "message": "Could not read a chat_id from the messages."}
    except Exception as e:
        return {"success": False, "message": f"Error: {e}"}
