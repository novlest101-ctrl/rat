import requests
import time
import keyboard
import pyautogui
from PIL import Image
import io
import os

# --- НАСТРОЙКИ (ЗАПОЛНИТЬ!) ---
BOT_TOKEN = "123456789:AABBCCDD..." # Твой токен от BotFather
CHAT_ID = "123456789"               # Твой ID (узнай у @userinfobot)

last_update_id = 0

def send_screenshot():
    try:
        img = pyautogui.screenshot()
        buffer = io.BytesIO()
        img.save(buffer, format="JPEG")
        buffer.seek(0)
        
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
        files = {'photo': buffer}
        data = {'chat_id': CHAT_ID}
        requests.post(url, data=data, files=files)
        print("📸 Скриншот отправлен!")
    except Exception as e:
        print(f"❌ Ошибка скриншота: {e}")

def move_mouse(x, y):
    pyautogui.moveTo(x, y)
    print(f"🖱️ Перемещение: ({x}, {y})")

def click(btn='left'):
    pyautogui.click(button=btn)
    print(f"🖱️ Клик: {btn}")

def type_text(text):
    pyautogui.write(text)
    print(f"⌨️ Набрано: {text}")

def reboot_pc():
    os.system("shutdown /r /t 0")
    print("💻 Перезагрузка...")

def shutdown_pc():
    os.system("shutdown /s /t 0")
    print("💻 Выключение...")

print("🚀 Агент запущен. Жду команды...")

while True:
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
        response = requests.get(url).json()
        
        if response['ok']:
            updates = response['result']
            
            for update in updates:
                update_id = update['update_id']
                
                if update_id > last_update_id:
                    last_update_id = update_id
                    
                    if 'message' in update:
                        msg = update['message']
                        text = msg.get('text', '').lower().strip()
                        
                        if text == '/screenshot':
                            send_screenshot()
                        elif text == '/reboot':
                            reboot_pc()
                        elif text == '/shutdown':
                            shutdown_pc()
                        elif text.startswith('/move '):
                            coords = text.replace('/move ', '').split(',')
                            if len(coords) == 2:
                                move_mouse(int(coords[0]), int(coords[1]))
                        elif text.startswith('/click '):
                            btn = text.replace('/click ', '')
                            click(btn)
                        elif text.startswith('/type '):
                            type_text(text.replace('/type ', ''))
                            
                    elif 'callback_query' in update:
                        cb = update['callback_query']
                        data = cb['data']
                        
                        if data == 'screen_on':
                            send_screenshot()
                        elif data == 'reboot':
                            reboot_pc()
                        elif data == 'shutdown':
                            shutdown_pc()
                        elif data == 'mouse_left':
                            click('left')
                        elif data == 'mouse_right':
                            click('right')

    except Exception as e:
        print(f"⚠️ Ошибка цикла: {e}")
    
    time.sleep(1)