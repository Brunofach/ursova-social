"""Genera calendar.json e README.md (anteprima) dai post in content.py e dai file in posts/.
Uso: python3 tools/build_calendar.py <commit_sha_dei_media>"""
import json, sys, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import content

sha = sys.argv[1]
RAW = f"https://raw.githubusercontent.com/Brunofach/ursova-social/{sha}/posts"
CDN = f"https://cdn.jsdelivr.net/gh/Brunofach/ursova-social@{sha}/posts"
old = {}
cal_path = ROOT / "calendar.json"
if cal_path.exists():
    old = {p["id"]: p for p in json.loads(cal_path.read_text())["posts"]}

posts = []
for p in content.POSTS:
    e = dict(id=p["id"], date=p["date"], time="12:47", type=p["type"], title=p["title"],
             status=p.get("status", "pronto"))
    d = ROOT / "posts" / p["id"]
    if e["status"] == "pronto":
        if p["type"] == "carousel":
            e["images"] = [f"{RAW}/{p['id']}/{f.name}" for f in sorted(d.glob("[0-9][0-9].jpg"))]
        else:
            e["video"] = f"{CDN}/{p['id']}/reel.mp4"
            e["video_fallback"] = f"{RAW}/{p['id']}/reel.mp4"
            e["cover"] = f"{RAW}/{p['id']}/cover.jpg"
        e["caption"] = p["caption"] + "\n\n" + " ".join(p["tags"])
    prev = old.get(p["id"], {})
    # i media già in calendario restano fissati al loro commit
    for k in ("images", "video", "video_fallback", "cover", "media_id", "published_at", "error"):
        if k in prev: e[k] = prev[k]
    if prev.get("status") in ("pubblicato", "errore"): e["status"] = prev["status"]
    posts.append(e)

cal_path.write_text(json.dumps(dict(account="ursova.dev",
                                    timezone="Europe/Rome", posts=posts), ensure_ascii=False, indent=2))

# README: anteprima per la revisione mensile
G = {"pronto": "🟢 pronto", "pubblicato": "✅ pubblicato", "attesa_screen": "🟡 in attesa degli screen", "errore": "🔴 errore"}
md = ["# Ursova · calendario Instagram", "",
      "Post di @ursova.dev. Pubblicazione automatica lunedì, mercoledì e venerdì alle 12:47.", ""]
mesi = {}
for e in posts: mesi.setdefault(e["date"][:7], []).append(e)
for m, es in mesi.items():
    md += [f"## {m}", ""]
    for e in es:
        tipo = "Reel" if e["type"] == "reel" else "Carosello"
        md += [f"### {e['date']} · {tipo} · {G.get(e['status'], e['status'])}", f"**{e['title']}**", ""]
        if e["status"] in ("pronto", "pubblicato") and e["type"] == "carousel":
            md += [" ".join(f'<img src="posts/{e["id"]}/{Path(u).name}" width="140">' for u in e["images"]), ""]
        elif e["status"] in ("pronto", "pubblicato"):
            md += [f'<img src="posts/{e["id"]}/cover.jpg" width="140"> [Guarda il Reel](posts/{e["id"]}/reel.mp4)', ""]
        if "caption" in e:
            md += ["<details><summary>Caption</summary>", "", "```", e["caption"], "```", "</details>", ""]
(ROOT / "README.md").write_text("\n".join(md))
print(len(posts), "post")
