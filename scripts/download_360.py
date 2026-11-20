import urllib.request
import re
import json
import datetime
import os
import glob
from concurrent.futures import ThreadPoolExecutor, as_completed

ALBUM_URL = "https://photos.app.goo.gl/HkFZAXLn9yiZY65J9"
OUT_DIR = r"D:\codex\東吳大學校舍\tour_360"
IMG_DIR = os.path.join(OUT_DIR, "images")
THUMB_DIR = os.path.join(OUT_DIR, "thumbs")
os.makedirs(IMG_DIR, exist_ok=True)
os.makedirs(THUMB_DIR, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}


def fetch_album():
    req = urllib.request.Request(ALBUM_URL, headers=HEADERS)
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", errors="ignore")
    pattern = re.compile(
        r'\["([A-Za-z0-9_\-]+)",\["(https://lh3\.googleusercontent\.com/pw/[A-Za-z0-9_\-]+)",(\d+),(\d+),.*?\]\],(\d+),'
    )
    items = []
    seen = set()
    for m in pattern.finditer(html):
        pid, purl, w, h, ts = m.group(1), m.group(2), int(m.group(3)), int(m.group(4)), int(m.group(5))
        if purl in seen:
            continue
        seen.add(purl)
        items.append((ts, w, h, pid, purl))
    p360 = [x for x in items if x[1] == 6080 and x[2] == 3040]
    p360.sort(key=lambda x: x[0])
    print(f"Total album items parsed: {len(items)}, 360° (6080x3040) items: {len(p360)}")
    return p360


def download_one(idx, item):
    ts, w, h, pid, purl = item
    fname = f"pano_{idx:03d}.jpg"
    img_path = os.path.join(IMG_DIR, fname)
    thumb_path = os.path.join(THUMB_DIR, fname)

    req = urllib.request.Request(purl + "=w4096-h2048", headers=HEADERS)
    data = urllib.request.urlopen(req, timeout=60).read()
    with open(img_path, "wb") as f:
        f.write(data)

    req_t = urllib.request.Request(purl + "=w360-h180", headers=HEADERS)
    data_t = urllib.request.urlopen(req_t, timeout=30).read()
    with open(thumb_path, "wb") as f:
        f.write(data_t)

    dt = datetime.datetime.fromtimestamp(ts / 1000.0)
    return {
        "index": idx,
        "id": f"pano_{idx:03d}",
        "file": f"images/{fname}",
        "thumb": f"thumbs/{fname}",
        "timestamp_ms": ts,
        "time_str": dt.strftime("%H:%M:%S"),
        "date_str": dt.strftime("%Y-%m-%d %H:%M:%S"),
        "orig_w": w,
        "orig_h": h,
        "photo_id": pid,
        "size_kb": round(os.path.getsize(img_path) / 1024, 1),
    }


def main():
    p360 = fetch_album()
    # Clean old files so numbering is 100% consistent
    for d in (IMG_DIR, THUMB_DIR):
        for f in glob.glob(os.path.join(d, "pano_*.jpg")):
            os.remove(f)

    results = []
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(download_one, i + 1, item): i + 1 for i, item in enumerate(p360)}
        for fut in as_completed(futs):
            res = fut.result()
            results.append(res)
            if len(results) % 15 == 0 or len(results) == len(p360):
                print(f"Downloaded {len(results)}/{len(p360)}...")
    results.sort(key=lambda x: x["index"])
    for i, r in enumerate(results):
        r["gap_sec"] = 0 if i == 0 else round((r["timestamp_ms"] - results[i - 1]["timestamp_ms"]) / 1000.0, 1)

    manifest_path = os.path.join(OUT_DIR, "manifest_raw.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"Done! Saved manifest ({len(results)} items) to {manifest_path}")


if __name__ == "__main__":
    main()
