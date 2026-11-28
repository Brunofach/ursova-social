"""Render dei post Instagram Ursova: caroselli JPEG 1080x1350 e Reel MP4 1080x1920."""
import html, json, os, subprocess, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = Path(__file__).parent
FONTS = (BASE / "fonts").as_uri()
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE / "out"
ONLY = sys.argv[2] if len(sys.argv) > 2 else None

BLACK, YEL, CREAM = "#0A0A0A", "#FFD400", "#FAF7F0"
e = html.escape

CSS = f"""
@font-face{{font-family:Anton;src:url({FONTS}/anton-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:400;src:url({FONTS}/inter-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:500;src:url({FONTS}/inter-latin-500-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:600;src:url({FONTS}/inter-latin-600-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:700;src:url({FONTS}/inter-latin-700-normal.woff2)}}
@font-face{{font-family:Mono;font-weight:500;src:url({FONTS}/jetbrains-mono-latin-500-normal.woff2)}}
@font-face{{font-family:Mono;font-weight:700;src:url({FONTS}/jetbrains-mono-latin-700-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:var(--w);height:var(--h);overflow:hidden}}
body{{font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased;position:relative}}
.dark{{background:{BLACK};color:#fff}} .cream{{background:{CREAM};color:{BLACK}}}
.tag{{display:inline-block;background:{YEL};color:{BLACK};font-family:Mono;font-weight:700;
  letter-spacing:.08em;text-transform:uppercase;padding:12px 18px;font-size:26px}}
.brand{{font-family:Anton;letter-spacing:.12em;font-size:34px}}
.big{{font-family:Anton;text-transform:uppercase;line-height:1.02;letter-spacing:.005em}}
.big .ln{{display:block}}
.hl{{color:{YEL}}}
.sub{{font-weight:500;line-height:1.35}}
.mono{{font-family:Mono;font-weight:500;letter-spacing:.06em}}
.cubes{{position:absolute;display:grid;gap:10px}}
.cubes i{{display:block;background:{YEL}}}
.num{{display:inline-flex;align-items:center;justify-content:center;font-family:Anton;background:{BLACK};color:{YEL}}}
"""


def cubes(pattern, size, right, bottom, extra=""):
    rows = pattern.strip().split("/")
    cols = len(rows[0])
    cells = "".join(f'<i style="width:{size}px;height:{size}px;opacity:{1 if c=="#" else (0.35 if c=="+" else 0)}" class="cube"></i>'
                    for r in rows for c in r)
    return (f'<div class="cubes" style="right:{right}px;bottom:{bottom}px;grid-template-columns:repeat({cols},{size}px);{extra}">'
            f'{cells}</div>')


def lines(arr, cls="ln"):
    return "".join(f'<span class="{cls}">{e(x)}</span>' for x in arr)

# ---------------------------------------------------------------- caroselli

def slide_html(s, i, total, label=""):
    dark = s["kind"] in ("cover", "cta")
    theme = "dark" if dark else "cream"
    head = (f'<div style="position:absolute;top:70px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center">'
            f'<span class="tag">{e(s.get("label") or f"{label}  ·  {i}/{total}")}</span>'
            f'<span class="brand" style="color:{"#fff" if dark else BLACK}">URSOVA</span></div>')
    foot_txt = "SCORRI  ›››" if s["kind"] == "cover" else "ursova.it"
    foot = (f'<div class="mono" style="position:absolute;left:80px;bottom:70px;font-size:26px;'
            f'color:{YEL if dark else "#6b6b6b"}">{e(foot_txt)}</div>')
    body = ""
    if s["kind"] == "cover":
        body = (f'<div style="position:absolute;left:80px;right:80px;top:190px;bottom:150px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start">'
                f'<div class="big" style="font-size:150px">{lines(s["big"][:-1])}<span class="ln hl">{e(s["big"][-1])}</span></div>'
                f'<div class="sub" style="font-size:42px;margin-top:50px;color:#d9d9d9;max-width:760px">{e(s["sub"])}</div></div>'
                + cubes("..#/.##/###", 46, 80, 70))
    elif s["kind"] == "cta":
        body = (f'<div style="position:absolute;left:80px;right:80px;top:190px;bottom:150px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start">'
                f'<div class="big" style="font-size:118px">{lines(s["big"][:-1])}<span class="ln hl">{e(s["big"][-1])}</span></div>'
                f'<div class="sub" style="font-size:40px;margin-top:44px;color:#d9d9d9;max-width:840px">{e(s["sub"])}</div>'
                f'<div style="margin-top:70px;display:flex;gap:20px;flex-wrap:wrap">'
                f'<span style="background:{YEL};color:{BLACK};font-weight:700;font-size:38px;padding:26px 40px">Scrivici in DM</span>'
                f'<span style="border:3px solid {YEL};color:{YEL};font-weight:700;font-size:38px;padding:23px 40px">ursova.it</span></div></div>'
                + cubes("##./#../...", 34, 80, 70))
    elif s["kind"] == "steps":
        rows = "".join(
            f'<div style="display:flex;align-items:center;gap:34px;padding:26px 0;border-top:3px solid {BLACK}">'
            f'<span class="num" style="width:84px;height:84px;font-size:46px;flex:none">{k+1}</span>'
            f'<span style="font-size:42px;font-weight:600">{e(t)}</span></div>' for k, t in enumerate(s["steps"]))
        body = (f'<div style="position:absolute;left:80px;right:80px;top:190px;bottom:150px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start">'
                f'<div class="big" style="font-size:104px;margin-bottom:46px">{lines(s["big"])}</div>{rows}</div>')
    else:  # point
        n = s["n"]
        body = (f'<div style="position:absolute;left:80px;right:80px;top:190px;bottom:150px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start">'
                f'<span class="num" style="min-width:150px;height:150px;padding:0 26px;font-size:96px">{e(n)}</span>'
                f'<div class="big" style="font-size:{112 if max(len(x) for x in s["big"])<=16 else 92}px;margin-top:60px">{lines(s["big"])}</div>'
                f'<div style="width:120px;height:12px;background:{YEL};margin:48px 0 40px"></div>'
                f'<div class="sub" style="font-size:48px;color:#333;max-width:900px">{e(s["sub"])}</div></div>'
                + cubes(".#/##", 30, 80, 72))
    return (f'<!doctype html><html style="--w:1080px;--h:1350px"><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body class="{theme}">{head}{body}{foot}</body></html>')

# ---------------------------------------------------------------- reel

ANIM_JS = """
const ease=x=>1-Math.pow(1-x,3);
window.setT=function(t,D){
  document.querySelectorAll('[data-t]').forEach(el=>{
    const s=+el.dataset.t, d=+(el.dataset.d||0.45), k=el.dataset.a||'up';
    let p=Math.min(1,Math.max(0,(t-s)/d)); p=ease(p);
    let out=Math.min(1,Math.max(0,(t-(D-0.22))/0.22));
    let o=p*(1-out);
    if(k==='up'){el.style.opacity=o;el.style.transform=`translateY(${(1-p)*70}px)`}
    else if(k==='left'){el.style.opacity=o;el.style.transform=`translateX(${(1-p)*-90}px)`}
    else if(k==='pop'){el.style.opacity=o;el.style.transform=`scale(${0.6+0.4*p})`}
    else if(k==='wipe'){el.style.opacity=1-out;el.style.clipPath=`inset(0 ${(1-p)*100}% 0 0)`}
    else if(k==='fade'){el.style.opacity=o}
  });
  document.querySelectorAll('.cube').forEach((c,i)=>{
    const s=0.15+i*0.05, p=Math.min(1,Math.max(0,(t-s)/0.25));
    const base=+c.dataset.o; const out=Math.min(1,Math.max(0,(t-(D-0.22))/0.22));
    c.style.opacity=base*ease(p)*(1-out);
  });
  const bar=document.getElementById('bar'); if(bar) bar.style.width=(Math.min(1,t/D)*100)+'%';
}
"""


def A(t, a="up", d=0.45):
    return f'data-t="{t}" data-a="{a}" data-d="{d}"'


def reel_cubes(pattern, size, right, bottom):
    rows = pattern.strip().split("/")
    cols = len(rows[0])
    cells = "".join(f'<i class="cube" data-o="{1 if c=="#" else 0}" style="width:{size}px;height:{size}px;opacity:0"></i>'
                    for r in rows for c in r)
    return (f'<div class="cubes" style="right:{right}px;bottom:{bottom}px;grid-template-columns:repeat({cols},{size}px)">{cells}</div>')


def scene_html(sc, idx, total, D=None):
    D = D or sc["dur"]
    L = 90  # margine
    top = (f'<div style="position:absolute;top:150px;left:{L}px;right:{L}px;display:flex;justify-content:space-between;align-items:center">'
           f'<span class="brand" style="font-size:40px" {A(0,"fade",0.3)}>URSOVA</span>'
           f'<span class="mono" style="font-size:28px;color:#8a8a8a" {A(0,"fade",0.3)}>{idx:02d}/{total:02d}</span></div>'
           f'<div style="position:absolute;top:220px;left:{L}px;right:{L}px;height:6px;background:#222">'
           f'<div id="bar" style="height:6px;background:{YEL};width:0"></div></div>')
    k = sc["kind"]
    if k == "hook":
        big = "".join(f'<span class="ln" {A(0.1+j*0.14)}>{e(x)}</span>' for j, x in enumerate(sc["big"]))
        hl = (f'<div style="margin-top:46px;display:inline-block;background:{YEL};color:{BLACK};padding:18px 26px" {A(round(D*0.45,2),"wipe",0.5)}>'
              f'<span class="big" style="font-size:76px">{e(sc["hl"])}</span></div>') if sc.get("hl") else ""
        body = (f'<div style="position:absolute;left:{L}px;right:{L}px;top:560px">'
                f'<div class="big" style="font-size:150px">{big}</div>{hl}</div>' + reel_cubes("..#/.##/###", 54, 160, 470))
    elif k == "point":
        big = "".join(f'<span class="ln" {A(0.25+j*0.13)}>{e(x)}</span>' for j, x in enumerate(sc["big"]))
        code = (f'<div class="mono" style="margin-top:36px;font-size:44px;background:#1b1b1b;border:2px solid #333;'
                f'color:{YEL};padding:22px 28px;display:inline-block" {A(0.6,"left")}>{e(sc["code"])}</div>') if sc.get("code") else ""
        sz = 118 if max(len(x) for x in sc["big"]) <= 17 else 100
        body = (f'<div style="position:absolute;left:{L}px;right:{L}px;top:520px">'
                f'<span class="num" style="width:170px;height:170px;font-size:110px;background:{YEL};color:{BLACK}" {A(0,"pop",0.35)}>{e(sc["n"])}</span>'
                f'<div class="big" style="font-size:{sz}px;margin-top:64px">{big}</div>{code}'
                f'<div style="width:140px;height:12px;background:{YEL};margin:50px 0 40px" {A(round(D*0.35,2),"wipe",0.4)}></div>'
                f'<div class="sub" style="font-size:50px;color:#d6d6d6;max-width:820px" {A(round(D*0.42,2))}>{e(sc["sub"])}</div></div>')
    elif k == "vs":
        lt, rt = sc.get("lt", "PRONTO"), sc.get("rt", "SU MISURA")
        body = (f'<div style="position:absolute;left:{L}px;right:{L}px;top:520px">'
                f'<div style="display:flex;align-items:center;gap:26px" {A(0,"left",0.4)}>'
                f'<span class="num" style="width:110px;height:110px;font-size:68px;background:{YEL};color:{BLACK}">{e(sc["n"])}</span>'
                f'<span class="big" style="font-size:92px">{e(sc["head"])}</span></div>'
                f'<div style="margin-top:60px;background:#1a1a1a;border:2px solid #333;padding:44px 46px" {A(round(D*0.22,2))}>'
                f'<div class="mono" style="font-size:30px;color:#8a8a8a;margin-bottom:20px">{e(lt)}</div>'
                f'<div style="font-size:56px;font-weight:600;color:#bdbdbd;line-height:1.25">{e(sc["left"])}</div></div>'
                f'<div style="margin-top:30px;background:{YEL};color:{BLACK};padding:44px 46px" {A(round(D*0.52,2))}>'
                f'<div class="mono" style="font-size:30px;font-weight:700;margin-bottom:20px">{e(rt)}</div>'
                f'<div style="font-size:60px;font-weight:700;line-height:1.22">{e(sc["right"])}</div></div></div>')
    elif k == "flow":
        boxes = "".join(
            f'<div style="display:flex;align-items:center;gap:30px" {A(round(0.05*D+j*0.11*D,2),"left",0.4)}>'
            f'<span class="num" style="width:96px;height:96px;font-size:56px;background:{YEL};color:{BLACK};flex:none">{j+1}</span>'
            f'<span class="big" style="font-size:86px">{e(st)}</span></div>'
            + (f'<div style="width:8px;height:44px;background:{YEL};margin:8px 0 8px 44px" {A(round(0.05*D+j*0.11*D+0.3,2),"fade",0.3)}></div>' if j < len(sc["steps"]) - 1 else "")
            for j, st in enumerate(sc["steps"]))
        body = (f'<div style="position:absolute;left:{L}px;right:{L}px;top:380px">{boxes}'
                f'<div class="sub" style="font-size:52px;margin-top:60px;color:#fff;font-weight:600" {A(round(D*0.62,2))}>{e(sc["sub"])}</div></div>')
    else:  # cta
        body = (f'<div style="position:absolute;left:{L}px;right:{L}px;top:560px">'
                f'<div class="big" style="font-size:200px;letter-spacing:.06em" {A(0.05,"up",0.5)}>URSOVA</div>'
                f'<div class="sub" style="font-size:56px;margin-top:34px;color:#fff;font-weight:600;max-width:860px" {A(0.4)}>'
                f'Creiamo programmi su misura per gestire la tua azienda.</div>'
                f'<div style="margin-top:70px;display:inline-block;background:{YEL};color:{BLACK};font-weight:700;font-size:54px;padding:30px 46px" {A(0.85,"pop",0.4)}>Scrivici in DM</div>'
                f'<div class="mono" style="margin-top:40px;font-size:44px;color:{YEL}" {A(1.1,"fade")}>ursova.it</div></div>'
                + reel_cubes("###/##./#..", 46, 160, 470))
    return (f'<!doctype html><html style="--w:1080px;--h:1920px"><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body class="dark">{top}{body}<script>{ANIM_JS}</script></body></html>')


def encode_scene(page, html_path, dur, out_mp4):
    page.goto(html_path.as_uri())
    page.evaluate("document.fonts.ready")
    n = round(dur * 30)
    tmp = out_mp4.with_name(out_mp4.stem + ".part.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30",
                           "-movflags", "+faststart", str(tmp)], stdin=subprocess.PIPE)
    for f in range(n):
        page.evaluate(f"setT({f/30:.4f},{dur})")
        ff.stdin.write(page.screenshot(type="jpeg", quality=92))
    ff.stdin.close()
    if ff.wait() != 0:
        raise RuntimeError("ffmpeg fallito")
    tmp.rename(out_mp4)


def audio_len(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True, check=True).stdout)


def build_voice(voices, durs, out):
    """Una traccia: ogni frase parte 0,15 s dopo l'inizio della sua scena e la scena dura quanto la frase più il margine."""
    ins, flt = [], []
    for k, (v, D) in enumerate(zip(voices, durs)):
        if v:
            ins += ["-i", str(v)]
            flt.append(f"[{len(ins)//2-1}:a]aresample=48000,aformat=channel_layouts=mono,adelay=150,apad,atrim=0:{D}[a{k}]")
        else:
            flt.append(f"anullsrc=r=48000:cl=mono,atrim=0:{D}[a{k}]")
    flt.append("".join(f"[a{k}]" for k in range(len(durs))) + f"concat=n={len(durs)}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,aformat=channel_layouts=stereo[out]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(flt), "-map", "[out]",
                    "-c:a", "aac", "-b:a", "160k", "-ar", "48000", str(out)], check=True)


def main():
    sys.path.insert(0, str(BASE))
    import content
    OUT.mkdir(parents=True, exist_ok=True)
    work = BASE / "work"; work.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for p in content.POSTS:
            if p.get("status") == "attesa_screen" or (ONLY and ONLY not in p["id"]):
                continue
            d = OUT / p["id"]; d.mkdir(exist_ok=True)
            if p["type"] == "carousel":
                pg = br.new_page(viewport={"width": 1080, "height": 1350})
                tot = len(p["slides"])
                for i, s in enumerate(p["slides"], 1):
                    hp = work / f'{p["id"]}-{i}.html'; hp.write_text(slide_html(s, i, tot, p["slides"][0].get("label","")))
                    pg.goto(hp.as_uri()); pg.evaluate("document.fonts.ready")
                    pg.screenshot(path=str(d / f"{i:02d}.jpg"), type="jpeg", quality=92)
                pg.close()
            else:
                pg = br.new_page(viewport={"width": 1080, "height": 1920})
                parts = []
                durs, voices = [], []
                for i, sc in enumerate(p["scenes"], 1):
                    vo = BASE / "voice" / sc["voice"] if sc.get("voice") else None
                    D = round(audio_len(vo) + 0.15 + 0.45, 2) if vo else sc["dur"]
                    durs.append(D); voices.append(vo)
                    hp = work / f'{p["id"]}-s{i}.html'; hp.write_text(scene_html(sc, i, len(p["scenes"]), D))
                    mp = work / f'{p["id"]}-s{i}.mp4'
                    encode_scene(pg, hp, D, mp); parts.append(mp)
                lst = work / f'{p["id"]}.txt'; lst.write_text("".join(f"file '{m}'\n" for m in parts))
                final = d / "reel.mp4"; tmp = d / "reel.part.mp4"
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                                "-c", "copy", "-movflags", "+faststart", str(tmp)], check=True)
                if any(voices):
                    aud = work / f'{p["id"]}-voce.m4a'
                    build_voice(voices, durs, aud)
                    mux = d / "reel.mux.mp4"
                    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp), "-i", str(aud), "-map", "0:v", "-map", "1:a",
                                    "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", str(mux)], check=True)
                    tmp.unlink(); mux.rename(final)
                else:
                    tmp.rename(final)
                # copertina: frame finale della prima scena
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-sseof", "-0.6", "-i", str(parts[0]),
                                "-frames:v", "1", "-q:v", "2", str(d / "cover.jpg")], check=True)
                pg.close()
            print("ok", p["id"], flush=True)
        br.close()


if __name__ == "__main__":
    main()
