"""Upload finished Shorts PRIVATE (the owner publishes them), record the IDs, and confirm on YouTube that they really are private.
An older upload of the same Short stays listed under "replaces" in uploaded.json; nothing is ever deleted here.
usage: python pipeline/upload_shorts.py projects/<short> [projects/<short2> ...]"""
import json, os, sys, time
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from upload_youtube import access_token, upload, CA
done = {}
for p in sys.argv[1:]:
    meta = json.load(open(os.path.join(p, "upload.json"))); rec = os.path.join(p, "uploaded.json"); vid = os.path.join(p, "final_short.mp4")
    old = json.load(open(rec)) if os.path.exists(rec) else {}
    if old and os.path.getmtime(vid) < old.get("video_mtime", 0) + 1: print(p, "already uploaded:", old["youtube_id"]); done[old["youtube_id"]] = p; continue
    assert meta.get("privacyStatus", "private") == "private" and "publishAt" not in meta, p
    try: i = upload(vid, meta)
    except requests.HTTPError as e: print(p, "NOT uploaded:", e.response.text[:300]); break
    json.dump({"youtube_id": i, "privacy": "private", "video_mtime": os.path.getmtime(vid), **({"replaces": old.get("replaces", []) + [old["youtube_id"]]} if old else {})}, open(rec, "w")); done[i] = p
if done:
    time.sleep(20)
    r = requests.get("https://www.googleapis.com/youtube/v3/videos", params=dict(part="status,snippet,contentDetails", id=",".join(done)), headers={"Authorization": "Bearer " + access_token()}, verify=CA).json()
    for v in r["items"]:
        s = v["status"]; print("OK " if s["privacyStatus"] == "private" and not s.get("publishAt") else "WRONG ", "https://youtu.be/" + v["id"], s["privacyStatus"], s["uploadStatus"], v["contentDetails"]["duration"], v["snippet"]["title"])
