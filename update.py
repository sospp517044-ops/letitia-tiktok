# 找出 @letitiafurniture 最新的抖音影片編號，寫進 latest.json。抓不到就保留上一支。
import json, re, sys, urllib.request
USER = "letitiafurniture"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
req = urllib.request.Request(f"https://www.tiktok.com/embed/@{USER}", headers={"User-Agent": UA})
html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
html = html.replace("\\u002F", "/").replace("\\/", "/")
ids = set(re.findall(rf"@{USER}/video/(\d{{18,20}})", html))
print("found", len(ids))
if not ids:
    sys.exit("no videos found, keeping previous")
newest = max(ids, key=int)
try:
    old = json.load(open("latest.json", encoding="utf-8"))["id"]
except (OSError, ValueError, KeyError):
    old = "0"
if newest != old:
    with open("latest.json", "w", encoding="utf-8") as f:
        json.dump({"id": newest}, f)
    print("updated", newest)
else:
    print("no change, current", old)
