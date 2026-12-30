# 每天抓科技紫微網的幸運色，寫入 lucky.json
import json, re, sys, html, urllib.request, datetime

PAGES = {"雙魚座": "https://astro.click108.com.tw/daily_11.php?iAstro=11",
         "巨蟹座": "https://astro.click108.com.tw/daily_3.php?iAstro=3"}

def parse(sign, page):
    text = re.sub(r"(?is)<(script|style)\b.*?</\1>|<[^>]+>", " ", page)
    text = " ".join(html.unescape(text).split())
    if f"今日{sign}解析" not in text:
        return None
    m = re.search(r"(?<!\S)\d{1,2} ([\u4e00-\u9fff]{1,8}) 正?[東西南北]{1,2}方向?", text)
    return m.group(1) if m else None

def main():
    colors = {}
    for sign, url in PAGES.items():
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            raw = urllib.request.urlopen(req, timeout=30).read()
            enc = "utf-8" if b"utf-8" in raw[:3000].lower() else "cp950"
            color = parse(sign, raw.decode(enc, "replace"))
            print(sign, color)
            if color:
                colors[sign] = color
        except Exception as e:
            print(sign, "失敗:", e)
    if not colors:
        sys.exit("兩個星座都抓不到，保留舊資料")
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    with open("lucky.json", "w", encoding="utf-8") as f:
        json.dump({"date": now.strftime("%Y-%m-%d"), "colors": colors}, f, ensure_ascii=False)

if __name__ == "__main__":
    main()
