import time
import requests

bot_token = '8840756856:AAHEFqkibWw-6pwPP-m8HKJW1WJz0wqWApg'
bot_chatID = '5024789921'

def telegram_bot_sendtext(bot_message):
    send_text = 'https://api.telegram.org/bot' + bot_token + '/sendMessage?chat_id=' + bot_chatID + '&text=' + bot_message
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        requests.get(send_text, headers=headers)
    except:
        pass

def check_sweeps():
    url = "https://binance.com"
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers).json()
        prev = response[-2]
        curr = response[-1]
        state_key = "1H_" + str(int(curr[0]))
        
        prev_open, prev_high, prev_low, prev_close = float(prev[1]), float(prev[2]), float(prev[3]), float(prev[4])
        curr_open, curr_high, curr_low, curr_close = float(curr[1]), float(curr[2]), float(curr[3]), float(curr[4])
        
        is_prev_sell = prev_close < prev_open
        is_prev_buy  = prev_close > prev_open
        is_curr_buy  = curr_close > curr_open
        is_curr_sell = curr_close < curr_sell
        
        if is_curr_buy and curr_low < prev_low and curr_close > prev_low and is_prev_sell:
            if state_key not in triggered_alerts:
                telegram_bot_sendtext("🟢 BTCUSDT (1H) - BUY SIGNAL: Swept Sell LOW!")
                triggered_alerts.add(state_key)
                
        if is_curr_sell and curr_high > prev_high and curr_close < prev_high and is_prev_buy:
            if state_key not in triggered_alerts:
                telegram_bot_sendtext("🔴 BTCUSDT (1H) - SELL SIGNAL: Swept Buy HIGH!")
                triggered_alerts.add(state_key)
    except:
        pass

triggered_alerts = set()
telegram_bot_sendtext("🚀 Cloud Sweep Bot Active on 1H Timeframe with 0% Delay!")

while True:
    try:
        check_sweeps()
        time.sleep(10)  # Cloud scans at top speed every 10 seconds perfectly
    except:
        time.sleep(5)
