import telebot
from telebot import types
import requests

# حط التوكن بتاعك هنا
TOKEN = "8579192236:AAFScFIIrbTaZTSYKOthVIQwYwKCZYF1ahY"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    # إنشاء لوحة الأزرار الشفافة
    markup = types.InlineKeyboardMarkup()
    
    # إنشاء زرار بيطلب الـ IP (مثال)
    btn = types.InlineKeyboardButton(text="🔍 فحص IP معين", callback_data="check_ip")
    markup.add(btn)
    
    bot.reply_to(message, "مرحباً بك في بوت التتبع! اختر من القائمة:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data == "check_ip":
        msg = bot.send_message(call.message.chat.id, "من فضلك أرسل عنوان الـ IP الآن:")
        bot.register_next_step_handler(msg, process_ip)

def process_ip(message):
    target_ip = message.text
    try:
        res = requests.get(f'https://ipapi.co/{target_ip}/json/').json()
        if 'city' in res:
            # تجهيز التقرير
            report = f"📍 الموقع: {res.get('city')}, {res.get('country_name')}\n🌐 الشركة: {res.get('org')}"
            
            # زرار شفاف يفتح جوجل مابس مباشرة
            map_url = f"https://www.google.com/maps?q={res.get('latitude')},{res.get('longitude')}"
            map_markup = types.InlineKeyboardMarkup()
            map_btn = types.InlineKeyboardButton(text="🗺️ فتح الخريطة", url=map_url)
            map_markup.add(map_btn)
            
            bot.send_message(message.chat.id, report, reply_markup=map_markup)
        else:
            bot.send_message(message.chat.id, "❌ الـ IP غير صحيح.")
    except:
        bot.send_message(message.chat.id, "⚠️ حدث خطأ في الاتصال.")

print("🤖 البوت يعمل الآن...")
bot.infinity_polling()
