import os
import telebot

# إعداد مفاتيح التشغيل
API_TOKEN = 8518449435:AAFVqtifHgnLkfrSByjo8X2qI6XSr5ovPtU BotFather
bot = telebot.TeleBot(API_TOKEN)

# رسالة الترحيب وعرض السعر (99 يورو)
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "👋 مرحباً بك في منصة MONEY TSUNAMI للسيادة الرقمية.\n\n"
        "🚀 نحن نقدم لك خدمات متقدمة في الأرشفة، الاستنساخ الرقمي، والحلول التقنية.\n\n"
        "💎 **خطة الاشتراك البريميوم:**\n"
        "السعر: 99 يورو شهرياً.\n"
        "الميزات: وصول كامل للمصفوفة + دعم تقني خاص.\n\n"
        "💳 **لإتمام الاشتراك فوراً، يرجى الدفع عبر Binance ID:**\n"
        "ID: `1212775768`\n\n"
        "⚠️ بعد الدفع، أرسل صورة الإيصال هنا وسيقوم فريقنا بتفعيل حسابك فوراً."
    )
    bot.reply_to(message, welcome_text, parse_mode='Markdown')

# التعامل مع أي رسالة أخرى (تحويلها لك كبائع)
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, "شكراً لرسالتك. سيتم الرد عليك من قبل القسم المختص في أقرب وقت ممكن.")

# تشغيل البوت للأبد
if __name__ == "__main__":
    print("Money Tsunami Bot is Running...")
    bot.infinity_polling()
