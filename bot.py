import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import json
import os

# =========================
# BOT TOKEN
# =========================
API_KEY = "8600873262:AAEUrysyeXur6fA2RGTxgeNSOko6xEOezsI"

bot = telebot.TeleBot(API_KEY)

# =========================
# DATABASE FILE
# =========================
DATA_FILE = "keywords.json"

# Load saved keywords
if os.path.exists(DATA_FILE):
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            keywords = json.load(f)
    except:
        keywords = {}
else:
    keywords = {}

# =========================
# SAVE FUNCTION
# =========================
def save_keywords():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(keywords, f, indent=4, ensure_ascii=False)

# =========================
# /START COMMAND
# =========================
@bot.message_handler(commands=["start"])
def handle_start(message):
    markup = InlineKeyboardMarkup()
    markup.add(
        InlineKeyboardButton(
            "🚀 Start",
            callback_data="start_add_keyword"
        )
    )

    welcome_text = (
        "🚀 *Welcome to the Renix AI Bot!*\n\n"
        "I can help you auto-reply in your Telegram group using keywords.\n\n"
        "➤ Telegram: https://t.me/ak_ai_tracker\n"
        "➤ YouTube: https://youtube.com/@renixai1?si=SE0c3_NFFxWlpq1m\n"
        "➤ Instagram: https://www.instagram.com/renix_ai?igsh=N3I2NW1lamFwbXkz\n"
        "➤ Facebook: https://www.facebook.com/share/18hmBkFkhb/\n\n"
        "Tap *Start* below to add a keyword + link."
    )

    bot.send_message(
        message.chat.id,
        welcome_text,
        parse_mode="Markdown",
        reply_markup=markup
    )

# =========================
# START BUTTON
# =========================
@bot.callback_query_handler(func=lambda call: call.data == "start_add_keyword")
def callback_start(call):
    msg = bot.send_message(
        call.message.chat.id,
        "📝 Please type your keyword:"
    )
    bot.register_next_step_handler(msg, get_keyword)

# =========================
# GET KEYWORD
# =========================
def get_keyword(message):
    keyword = message.text.strip().lower()

    if not keyword:
        bot.send_message(
            message.chat.id,
            "❌ Keyword cannot be empty."
        )
        return

    msg = bot.send_message(
        message.chat.id,
        "🔗 Now send the link or message you want to associate with this keyword:"
    )

    bot.register_next_step_handler(
        msg,
        lambda m: save_keyword_pair(m, keyword)
    )

# =========================
# SAVE KEYWORD
# =========================
def save_keyword_pair(message, keyword):
    response = message.text.strip()

    keywords[keyword] = response
    save_keywords()

    bot.send_message(
        message.chat.id,
        "✅ Your keyword has been saved successfully."
    )

# =========================
# AUTO REPLY IN GROUPS
# =========================
@bot.message_handler(func=lambda message: True, content_types=["text"])
def auto_reply(message):

    if message.chat.type in ["group", "supergroup"]:

        key = message.text.strip().lower()

        if key in keywords:
            bot.reply_to(
                message,
                keywords[key]
            )

# =========================
# /LIST COMMAND
# =========================
@bot.message_handler(commands=["list"])
def list_keywords(message):

    if not keywords:
        bot.send_message(
            message.chat.id,
            "❌ No keywords saved yet."
        )
        return

    text = "📋 *Stored Keywords:*\n\n"

    for keyword, value in keywords.items():
        text += f"➤ `{keyword}` → {value}\n"

    bot.send_message(
        message.chat.id,
        text,
        parse_mode="Markdown"
    )

# =========================
# /REMOVE COMMAND
# =========================
@bot.message_handler(commands=["remove"])
def remove_keyword(message):
    msg = bot.send_message(
        message.chat.id,
        "🗑 Type the keyword you want to delete:"
    )

    bot.register_next_step_handler(
        msg,
        delete_keyword
    )

# =========================
# DELETE KEYWORD
# =========================
def delete_keyword(message):

    key = message.text.strip().lower()

    if key in keywords:

        del keywords[key]
        save_keywords()

        bot.send_message(
            message.chat.id,
            f"✅ Keyword '{key}' removed successfully."
        )

    else:
        bot.send_message(
            message.chat.id,
            "❌ Keyword not found."
        )

# =========================
# /SETTINGS COMMAND
# =========================
@bot.message_handler(commands=["settings"])
def settings(message):
    bot.send_message(
        message.chat.id,
        "⚙️ Settings feature is coming soon..."
    )

# =========================
# BOT COMMAND MENU
# =========================
bot.set_my_commands([
    telebot.types.BotCommand("start", "Start the bot"),
    telebot.types.BotCommand("list", "View all keywords"),
    telebot.types.BotCommand("remove", "Delete a keyword"),
    telebot.types.BotCommand("settings", "Bot settings")
])

# =========================
# START BOT
# =========================
print("✅ Renix AI Bot is running...")

bot.infinity_polling(skip_pending=True)
