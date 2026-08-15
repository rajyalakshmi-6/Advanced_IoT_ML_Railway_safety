import requests
import time

TOKEN = "8262221078:AAGisZraPgTzKHMSHRXYqjUqt_9QIptWlYE"
URL = f"https://api.telegram.org/bot{TOKEN}/getUpdates"

print("1. Open Telegram and find your bot: @Trackmonitoring_bot")
print("2. Send the message '/start' or 'hello' to the bot.")
print("3. Waiting for your message here...")

while True:
    try:
        response = requests.get(URL)
        data = response.json()
        
        if data['ok'] and len(data['result']) > 0:
            last_msg = data['result'][-1]
            chat_id = last_msg['message']['chat']['id']
            first_name = last_msg['message']['chat']['first_name']
            
            print(f"\nSUCCESS! Found message from {first_name}")
            print(f"YOUR CHAT ID IS: {chat_id}")
            print(f"\nPlease copy this ID and tell the AI agent, or just remember it.")
            break
        
        time.sleep(2)
        print(".", end="", flush=True)
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(2)
