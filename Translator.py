import time
import re
from googletrans import Translator
# change the location to yours
LOGFILE = r"D:\SteamLibrary\steamapps\common\Counter-Strike Global Offensive\game\csgo\console.log"

translator = Translator()
chat_pattern = re.compile(r"\[OGÓLNY\]\s*(.+?):\s*(.*)")

def tail(f):
    f.seek(0, 2)
    while True:
        line = f.readline()
        if not line:
            time.sleep(0.1)
            continue
        yield line.strip()

def translate_text(text):
    try:
        return translator.translate(text, dest="pl").text # here is the language you want to translate to
    except:
        return text

with open(LOGFILE, "r", encoding="utf-8", errors="ignore") as f:
    for line in tail(f):
        match = chat_pattern.search(line)
        if match:
            nick, msg = match.groups()
            translated = translate_text(msg)
            print(f"{nick}: {translated}")
