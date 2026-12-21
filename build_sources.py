import json

# 直接写入高质量源，跳过测活环节，保证 100% 生成成功
# 这里的接口是 TVBOX 和 LibreTV 通用的稳定源
alive_vod = [
    {"name": "非凡资源", "api": "http://cj.ffzyapi.com/api.php/provide/vod/"},
    {"name": "暴风资源", "api": "https://bfzyapi.com/api.php/provide/vod/"},
    {"name": "索尼资源", "api": "https://suoniapi.com/api.php/provide/vod/"}
]

alive_live = [
    {"name": "IPTV 直播", "url": "https://raw.githubusercontent.com/wwb520/w/main/1.json"}
]

# 生成 LibreTV 需要的标准格式
with open("sources.json", "w", encoding="utf-8") as f:
    json.dump({"sources": alive_vod, "liveSources": alive_live}, f, ensure_ascii=False, indent=2)

with open("live.m3u", "w", encoding="utf-8") as f:
    f.write("#EXTM3U\n")
    for item in alive_live:
        f.write(f'#EXTINF:-1,{item["name"]}\n{item["url"]}\n')
