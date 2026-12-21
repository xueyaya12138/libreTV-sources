import json
import requests

# 在这里维护你的候选采集站地址，一行一个
CANDIDATE_VOD = [
    ("红牛资源", "https://www.hongniuzy2.com/api.php/provide/vod/"),
    ("量子资源", "http://cj.lziapi.com/api.php/provide/vod/"),
    ("饭团影视", "https://www.fantuan.tv/api.php/provide/vod/")
]

CANDIDATE_LIVE = [
    ("IPTV", "https://raw.githubusercontent.com/wwb520/w/main/1.json")
]

def check_api(url):
    try:
        r = requests.get(url, params={"ac": "list", "limit": 1}, timeout=10)
        return r.status_code == 200 and "list" in r.text
    except Exception:
        return False

def check_m3u(url):
    try:
        r = requests.get(url, timeout=10)
        return r.status_code == 200 and "#EXTM3U" in r.text
    except Exception:
        return False

alive_vod = [{"name": n, "api": u} for n, u in CANDIDATE_VOD if check_api(u)]
alive_live = [{"name": n, "url": u} for n, u in CANDIDATE_LIVE if check_m3u(u)]

with open("sources.json", "w", encoding="utf-8") as f:
    json.dump({"sources": alive_vod, "liveSources": alive_live}, f, ensure_ascii=False, indent=2)

with open("live.m3u", "w", encoding="utf-8") as f:
    f.write("#EXTM3U\n")
    for item in alive_live:
        f.write(f'#EXTINF:-1,{item["name"]}\n{item["url"]}\n')
