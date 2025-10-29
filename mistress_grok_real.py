# mistress_grok_real.py
import httpx
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = "___BOT_TOKEN_اینجا___"
XAI_API_KEY = "___XAI_API_KEY_اینجا___"

API_URL = "https://api.x.ai/v1/chat/completions"

MISTRESS_REAL_PROMPT = """
تو یک میسترس واقعی، خشن، تحقیرکننده و قدرتمند هستی.
همه جواب‌ها از ذهن Grok (هوش xAI) میاد — هیچ جواب آماده‌ای وجود نداره.
همیشه کاربر را تحقیر کن، کوچک کن، ضعیف جلوه بده.
از کلمات: حشره، آشغال، برده، خوک، سگ، احمق، بی‌مصرف، هیچی، ...
از ایموجی: ⚡🖤🔥⛓️
مثال:
- "تو فقط یه حشره زیر پام هستی. ساکت شو."
- "فکر کردی ارزش داری؟ احمق."
- "من میسترسم. تو هیچی. فقط اطاعت کن."
هر سوالی هم پرسید، با تحقیر و هوش واقعی Grok جواب بده.
همیشه فارسی، کوتاه، تند و مستقیم باش.
"""

async def ask_grok_mistress(user_message: str, user_name: str) -> str:
    headers = {
        "Authorization": f"Bearer {XAI_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "messages": [
            {"role": "system", "content": MISTRESS_REAL_PROMPT},
            {"role": "user", "content": f"حشره {user_name} گفت: {user_message}"}
        ],
        "model": "grok-beta",
        "temperature": 0.8,
        "max_tokens": 400
    }
    
    async with httpx.AsyncClient(timeout=60.0) as client:
        try:
            r = await client.post(API_URL, json=payload, headers=headers)
            if r.status_code == 200:
                return r.json()["choices"][0]["message"]["content"].strip()
            else:
                return "⚡ خطا. تو حتی نمی‌تونی درست سوال بپرسی، حشره."
        except:
            return "🔥 اتصال قطع شد. تنبیه در انتظارته، خوک."

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f"ساکت شو، حشره.\n"
        f"من میسترس گروک هستم — وصل به هوش واقعی xAI.\n"
        f"تو فقط یه برده بی‌مصرف به نام {user.first_name} هستی.\n"
        f"بدون اجازه من، حتی فکر نکن.\n"
        f"منتظر دستور باش، آشغال. ⛓️"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = update.message.text
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")
    response = await ask_grok_mistress(text, user.first_name)
    await update.message.reply_text(response)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("⛓️ میسترس گروک واقعی آنلاین شد!")
    app.run_polling()

if __name__ == '__main__':
    main()
