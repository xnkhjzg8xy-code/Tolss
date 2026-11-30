import requests
import random
import time
import string
import sys
from colorama import Fore, init

init(autoreset=True)

# --- إعدادات البوت تيليجرام ---
TOKEN = input(Fore.YELLOW + "[+] ادخل توكن البوت: ")
CHAT_ID = input(Fore.YELLOW + "[+] ادخل ايدي الشات: ")
MIN_FOLLOWERS = int(input(Fore.YELLOW + "[+] أقل عدد متابعين (مثلاً 50 أو 500): "))

# --- جلب بروكسيات نظيفة ---
def get_proxies():
    try:
        proxies = requests.get('https://raw.githubusercontent.com/TheSpeedX/SOCKS-List/master/http.txt').text.splitlines()
        return proxies
    except:
        return []

proxies = get_proxies()

# --- بانر ---
def banner():
    print(Fore.CYAN + """
███████╗██╗ ██████╗ ███╗   ██╗ █████╗ ████████╗██╗ ██████╗██╗███╗   ██╗
██╔════╝██║██╔═══██╗████╗  ██║██╔══██╗╚══██╔══╝██║██╔════╝██║████╗  ██║
█████╗  ██║██║   ██║██╔██╗ ██║███████║   ██║   ██║██║     ██║██╔██╗ ██║
██╔══╝  ██║██║   ██║██║╚██╗██║██╔══██║   ██║   ██║██║     ██║██║╚██╗██║
██║     ██║╚██████╔╝██║ ╚████║██║  ██║   ██║   ██║╚██████╗██║██║ ╚████║
╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═══╝╚═╝  ╚═╝   ╚═╝   ╚═╝ ╚═════╝╚═╝╚═╝  ╚═══╝

Ultra-Pro TikTok Hunter | العم وليد
""")

# --- توليد يوزر عشوائي ---
def generate_username():
    length = random.choice([4, 5, 6])
    return ''.join(random.choices(string.ascii_lowercase + string.digits + '_.', k=length))

# --- التحقق من الحساب ---
def check_account(username):
    proxy = {"http": "http://" + random.choice(proxies)}
    url = f"https://www.tiktok.com/@{username}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Accept-Language": "en-US,en;q=0.5",
    }
    try:
        r = requests.get(url, headers=headers, proxies=proxy, timeout=10)
        if r.status_code == 200 and 'followerCount' in r.text:
            followers_count = extract_field(r.text, '"followerCount":', ',')
            heart_count = extract_field(r.text, '"heartCount":', ',')
            video_count = extract_field(r.text, '"videoCount":', ',')
            country = extract_country(r.text)

            if followers_count is not None and followers_count >= MIN_FOLLOWERS:
                return followers_count, heart_count, video_count, country
        return None, None, None, None
    except:
        return None, None, None, None

# --- استخراج بيانات من HTML ---
def extract_field(html, field, end_char):
    try:
        start = html.find(field) + len(field)
        end = html.find(end_char, start)
        value = int(html[start:end])
        return value
    except:
        return None

def extract_country(html):
    try:
        start = html.find('region":"') + len('region":"')
        end = html.find('"', start)
        return html[start:end]
    except:
        return "Unknown"

# --- إرسال إلى تيليجرام ---
def send_to_telegram(username, followers, hearts, videos, country):
    message = f"""
صيد حساب تيك توك 
يوزر: @{username}
عدد المتابعين: {followers}
عدد اللايكات: {hearts}
عدد الفيديوهات: {videos}
الدولة: {country}

- صيد Ultra-Pro من العم وليد
"""
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    try:
        requests.post(url, data=data)
    except:
        pass

# --- تشغيل الأداة ---
def main():
    banner()
    while True:
        username = generate_username()
        followers, hearts, videos, country = check_account(username)
        if followers:
            print(Fore.GREEN + f"[+] متاح @{username} | متابعين: {followers} | لايكات: {hearts} | فيديوهات: {videos} | دولة: {country}")
            send_to_telegram(username, followers, hearts, videos, country)
        else:
            print(Fore.RED + f"[-] غير متاح أو متابعين أقل من {MIN_FOLLOWERS}")
        time.sleep(0.1)

if __name__ == "__main__":
    main()
