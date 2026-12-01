import telebot
from telebot import types

BOT_TOKEN = "123456789:AABBCCDD..." 

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    
    btn_screen = types.InlineKeyboardButton("📸 Скриншот", callback_data='screen_on')
    btn_reboot = types.InlineKeyboardButton("🔄 Перезагрузка", callback_data='reboot')
    btn_shutdown = types.InlineKeyboardButton("❌ Выкл.", callback_data='shutdown')
    btn_mouse_l = types.InlineKeyboardButton("🖱️ ЛКМ", callback_data='mouse_left')
    btn_mouse_r = types.InlineKeyboardButton("🖱️ ПКМ", callback_data='mouse_right')
    
    markup.add(btn_screen, btn_reboot, btn_shutdown, btn_mouse_l, btn_mouse_r)
    
    bot.reply_to(message, "Выберите действие:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def process_callback(call):
    bot.answer_callback_query(call.id, f"Команда '{call.data}' отправлена на ПК!")
    command_msg = f"[CMD] {call.data}"
    bot.send_message(call.message.chat.id, command_msg)

if __name__ == "__main__":
    print("🤖 Бот запущен...")
    bot.infinity_polling()