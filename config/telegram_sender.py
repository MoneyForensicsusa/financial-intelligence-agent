import os
import asyncio
from dotenv import load_dotenv
import telegram

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


async def send_briefing(message: str):
    """
    Sends the daily briefing to your Telegram.
    Splits long messages if needed — Telegram has a 4096 char limit.
    """
    bot = telegram.Bot(token=TELEGRAM_BOT_TOKEN)

    # Telegram max message length is 4096 characters
    # Split into chunks if briefing is too long
    max_length = 4096

    if len(message) <= max_length:
        await bot.send_message(
            chat_id=TELEGRAM_CHAT_ID,
            text=message,
            parse_mode="Markdown"
        )
    else:
        # Split into chunks
        chunks = [message[i:i+max_length]
                  for i in range(0, len(message), max_length)]
        for chunk in chunks:
            await bot.send_message(
                chat_id=TELEGRAM_CHAT_ID,
                text=chunk,
                parse_mode="Markdown"
            )
            await asyncio.sleep(1)  # Small delay between chunks

    print("✅ Briefing sent to Telegram successfully")


def send_briefing_sync(message: str):
    """Synchronous wrapper for the async send function"""
    asyncio.run(send_briefing(message))


async def send_test_message():
    """Quick test to verify Telegram connection works"""
    test_msg = """🤖 *Money Forensics Intelligence System*
    
✅ Connection test successful\!

Your daily briefing system is connected and ready\.

_Powered by Money Forensics Intelligence System_"""

    bot = telegram.Bot(token=TELEGRAM_BOT_TOKEN)
    await bot.send_message(
        chat_id=TELEGRAM_CHAT_ID,
        text=test_msg,
        parse_mode="MarkdownV2"
    )
    print("✅ Test message sent to Telegram")


if __name__ == "__main__":
    asyncio.run(send_test_message())