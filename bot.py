
import os
import telebot
from telebot import types

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

ADS = []

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("🏡 Uy sotiladi", "🏢 Kvartira")
    markup.row("🔑 Ijara", "🌳 Yer uchastkasi")
    markup.row("➕ E'lon joylash", "📞 Aloqa")

    bot.send_message(
        message.chat.id,
        "Assalomu alaykum!\n"
        "🏠 ANGREN UYBOT ga xush kelibsiz!\n\n"
        "Kerakli bo'limni tanlang:",
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text in [
    "🏡 Uy sotiladi", "🏢 Kvartira", "🔑 Ijara", "🌳 Yer uchastkasi"
])
def show_ads(message):
    category = message.text
    found = [a for a in ADS if a["category"] == category]

    if not found:
        bot.send_message(message.chat.id, "Hozircha bu bo'limda e'lon yo'q.")
        return

    for ad in found:
        bot.send_message(
            message.chat.id,
            f"🏠 {ad['title']}\n"
            f"💰 Narxi: {ad['price']}\n"
            f"📍 Manzil: {ad['address']}\n"
            f"📞 Telefon: {ad['phone']}"
        )

@bot.message_handler(func=lambda m: m.text == "📞 Aloqa")
def contact(message):
    bot.send_message(message.chat.id, "Admin bilan bog'lanish: @Angrenuytopbot")

@bot.message_handler(func=lambda m: m.text == "➕ E'lon joylash")
def add_ad(message):
    bot.send_message(
        message.chat.id,
        "E'lon joylash uchun admin bilan bog'laning: @Angrenuytopbot"
    )

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.send_message(message.chat.id, "ANGREN UYBOT — uy topish xizmati.")

bot.infinity_polling()
