#!/usr/bin/env python3
"""Render split-layout story slides (STORY_SPEC.md section 3b).

usage: python3 render/build_split.py OUTDIR split/SAL-004.json [more.json ...]
       python3 render/build_split.py --check split/SAL-004.json ...   (validate only, no rendering)

Each story file is described in render/SPLIT_FORMAT.md. Needs: opencv-python, numpy, playwright
(with a Chrome or Chromium; set CHROME=/path/to/chrome to pick one), and the Inter font.
"""
import sys, os, html, json, base64, csv
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
A = lambda f: os.path.join(HERE, "assets", f)
ICON = A("icon.svg")
NAVY = "#0B1F33"
SCC = "Save → Confirm → Recall"
TEMPLATES = ["Phone in hand", "Two monitors", "Phone + laptop", "Take a picture", "Laptop"]
SCREENS = {"Phone in hand": 1, "Two monitors": 2, "Phone + laptop": 2, "Take a picture": 1, "Laptop": 1}
KINDS = {"tag", "user", "ai", "review", "saved", "got", "doc"}
e = html.escape


# ---------------------------------------------------------------- validation
def picks():
    p = os.path.join(REPO, "review", "slide-templates.csv")
    return {r["story"]: [r[f"slide{i}"] for i in range(1, 6)] for r in csv.DictReader(open(p))}

def check(st, pk):
    errs = []
    sid = st.get("id", "?")
    for k in ("id", "item", "link", "slides"):
        if k not in st: errs.append(f"missing {k}")
    sl = st.get("slides", [])
    if len(sl) != 5: errs.append(f"{len(sl)} slides, need 5")
    want = pk.get(sid)
    for i, s in enumerate(sl, 1):
        t = s.get("template")
        if t not in TEMPLATES: errs.append(f"slide {i}: unknown template {t!r}")
        elif want and t != want[i - 1]: errs.append(f"slide {i}: template {t!r}, locked pick is {want[i-1]!r}")
        for k in ("h1", "h2", "body", "screens"):
            if k not in s: errs.append(f"slide {i}: missing {k}")
        if t in SCREENS and len(s.get("screens", [])) != SCREENS[t]:
            errs.append(f"slide {i}: {t} needs {SCREENS[t]} screen(s)")
        if i > 1 and not s.get("label"): errs.append(f"slide {i}: missing label")
        if not 1 <= len(s.get("body", [])) <= 2: errs.append(f"slide {i}: body needs 1 or 2 lines")
        has_review = False
        for scr in s.get("screens", []):
            if not scr: errs.append(f"slide {i}: empty screen")
            for it in scr:
                if not isinstance(it, list) or not it or it[0] not in KINDS:
                    errs.append(f"slide {i}: bad item {it!r}"); continue
                if it[0] in ("review", "doc") and (len(it) != 3 or not isinstance(it[2], list)):
                    errs.append(f"slide {i}: {it[0]} needs [kind, title, [lines]]")
                if it[0] == "review": has_review = True
        if any(it and it[0] == "saved" for scr in s.get("screens", []) for it in scr) and not has_review:
            errs.append(f"slide {i}: a save needs the review card (Confirm / Edit / Cancel) on the same slide")
        if len(s.get("h1", "")) > 48 or len(s.get("h2", "")) > 48: errs.append(f"slide {i}: headline line over 48 characters")
        if sum(len(b) for b in s.get("body", [])) > 130: errs.append(f"slide {i}: body over 130 characters")
    import re as _re
    if _re.search(r"&[a-zA-Z]+;|&#\d+;|<[a-zA-Z/]", json.dumps(st, ensure_ascii=False)):
        errs.append("contains HTML (e.g. &nbsp; or a tag): write plain text")
    if sl and t_of(sl[0]) and not any(it[0] == "review" for scr in sl[0].get("screens", []) for it in scr):
        errs.append("slide 1: the hook shows the whole story, including the review card")
    return [f"{sid}: {x}" for x in errs]

def t_of(s): return s.get("template")


# ---------------------------------------------------------------- the chat screen
def chat(items, w, h, phone, dodge=None):
    parts = []
    for it in items:
        k = it[0]
        if k == "tag": parts.append(f'<div class="tag">{e(it[1])}</div>')
        elif k == "user": parts.append(f'<div class="u">{e(it[1])}</div>')
        elif k == "ai": parts.append(f'<div class="a">{e(it[1]).replace(chr(10), "<br>")}</div>')
        elif k == "saved": parts.append(f'<div class="chip ok">✓ {e(it[1])}</div>')
        elif k == "got": parts.append(f'<div class="chip got">↺ {e(it[1])}</div>')
        elif k == "doc":
            li = "".join(f"<div>{e(x)}</div>" for x in it[2])
            parts.append(f'<div class="u im"><div class="paper"><div class="pt">{e(it[1])}</div>{li}</div></div>')
        elif k == "review":
            li = "".join(f"<li>{e(x)}</li>" for x in it[2])
            parts.append(f'<div class="rv"><div class="rvh">{e(it[1])}</div><ul>{li}</ul><div class="rvn">Nothing is saved until you choose.</div>'
                         f'<div class="btns"><span class="b on">Confirm</span><span class="b">Edit</span><span class="b">Cancel</span></div></div>')
    if phone:
        bar = (f'<div class="sb"><span>9:41</span><span>●●● ▮</span></div>'
               f'<div class="hd"><i>≡</i>AI Assistant</div><div class="in">Message…</div>')
        top, side, fs, fmin, bottom = int(h * .127), int(w * .05), int(w * .092), int(w * .034), int(h * .095)
    else:
        bar = f'<div class="bar"><span class="dots"><span></span><span></span><span></span></span>AI Assistant</div>'
        top, side, fs, fmin, bottom = int(h * .115), int(w * .06), int(h * .075), int(h * .028), int(h * .035)
    zx, z0, z1 = dodge or (99999, 0, 0)
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{w}px;height:{h}px;background:#fff;font-family:Inter,'Liberation Sans',sans-serif;color:#14202B;overflow:hidden;position:relative}}
.sb{{height:{int(h*.06)}px;display:flex;align-items:flex-end;justify-content:space-between;padding:0 {int(w*.07)}px {int(h*.007)}px;font-size:{int(h*.019)}px;font-weight:600}}
.hd{{height:{int(h*.057)}px;border-bottom:3px solid #E6ECF2;display:flex;align-items:center;justify-content:center;font-size:{int(h*.021)}px;font-weight:700;color:#123A5A;position:relative}}
.hd i{{position:absolute;left:{int(w*.06)}px;font-style:normal;color:#4A6378}}
.in{{position:absolute;left:{side}px;right:{side}px;bottom:{int(h*.025)}px;height:{int(h*.05)}px;border:3px solid #D5DEE7;border-radius:{int(h*.025)}px;display:flex;align-items:center;padding:0 {int(w*.045)}px;font-size:{int(h*.018)}px;color:#8A9BAA}}
.bar{{height:{int(h*.085)}px;background:#F3F6F9;border-bottom:2px solid #E1E7ED;display:flex;align-items:center;padding:0 {int(w*.03)}px;gap:14px;font-size:{int(h*.036)}px;font-weight:700;color:#123A5A}}
.dots span{{display:inline-block;width:{int(h*.016)}px;height:{int(h*.016)}px;border-radius:50%;background:#C9D3DC;margin-right:{int(h*.012)}px}}
#c{{position:absolute;top:{top}px;left:{side}px;right:{side}px;display:flex;flex-direction:column;gap:.5em;font-size:{fs}px;line-height:1.27}}
.tag{{align-self:stretch;background:#E3EEF7;color:#123A5A;font-weight:700;font-size:.58em;letter-spacing:.08em;text-transform:uppercase;padding:.42em .7em;border-radius:.45em}}
.u{{align-self:flex-end;max-width:84%;background:#2F6FDE;color:#fff;padding:.4em .6em;border-radius:.75em .75em .2em .75em}}
.a{{align-self:flex-start;max-width:92%;background:#F0F3F6;padding:.4em .6em;border-radius:.75em .75em .75em .2em}}
.im{{padding:.28em;width:72%}}
.paper{{background:#FBF8F1;color:#2A2A2A;border-radius:.35em;padding:.55em .65em;font-size:.6em;line-height:1.35;box-shadow:inset 0 0 0 2px #E4DCCB;transform:rotate(-1.2deg)}}
.pt{{font-weight:800;font-size:1.12em;margin-bottom:.3em;color:#1F2A33;letter-spacing:.02em}}
.chip{{align-self:center;font-weight:700;font-size:.7em;padding:.38em .9em;border-radius:2em}}
.ok{{background:#E2F3E8;color:#17663A}} .got{{background:#DCE8F5;color:#123A5A}}
.rv{{align-self:flex-start;max-width:96%;border:3px solid #9FB6CC;border-radius:.55em;padding:.45em .62em;background:#FAFCFE}}
.rvh{{font-weight:700;color:#123A5A;font-size:.85em}} .rv ul{{padding-left:1em;font-size:.85em;margin:.15em 0}} .rv li{{margin:.1em 0}}
.rvn{{font-size:.66em;color:#4A6378;margin-top:.3em}} .btns{{display:flex;flex-wrap:wrap;gap:.4em;margin-top:.38em}}
.b{{font-size:.7em;font-weight:700;padding:.32em .8em;border-radius:.45em;border:3px solid #9FB6CC;color:#123A5A}}
.b.on{{background:#123A5A;border-color:#123A5A;color:#fff}}
</style></head><body>{bar}<div id="c">{"".join(parts)}</div>
<script>(function(){{var c=document.getElementById('c'),fs={fs},ZX={zx},Z0={z0},Z1={z1},W={w};
 function dodge(){{for(var el of Array.from(c.children)){{var r=el.getBoundingClientRect();
   if(!(r.top<Z1&&r.bottom>Z0&&r.right>ZX))continue;
   if(el.classList.contains('chip')){{el.style.alignSelf='flex-start';continue;}}
   if(el.classList.contains('tag')){{el.style.marginRight=(W-{side}-ZX+20)+'px';continue;}}
   if(el.classList.contains('im')){{el.style.marginRight=(W-{side}-ZX+20)+'px';continue;}}
   var cs=getComputedStyle(el),pt=parseFloat(cs.paddingTop),pr=parseFloat(cs.paddingRight)+parseFloat(cs.borderRightWidth);
   var T=Math.max(0,Z0-r.top-pt),H=Math.min(r.bottom,Z1)-Math.max(r.top,Z0)+10,Wd=r.right-pr-ZX+10;
   var f1=document.createElement('span');f1.className='fz';f1.style.cssText='float:right;width:0;height:'+T+'px';
   var f2=document.createElement('span');f2.className='fz';f2.style.cssText='float:right;clear:right;width:'+Wd+'px;height:'+H+'px';
   el.insertBefore(f2,el.firstChild);el.insertBefore(f1,el.firstChild);}}}}
 function reset(){{c.querySelectorAll('.fz').forEach(x=>x.remove());for(var el of c.children){{el.style.alignSelf='';el.style.marginRight='';}}}}
 dodge();
 while(fs>{fmin}&&c.getBoundingClientRect().bottom>{h}-{bottom}){{fs-=1;c.style.fontSize=fs+'px';reset();dodge();}}
 document.body.dataset.fs=fs;document.body.dataset.over=(c.getBoundingClientRect().bottom>{h}-{bottom}/2)?1:0;}})();
</script></body></html>'''


# ---------------------------------------------------------------- photos
def green(img, lo=(40, 70, 70)):
    return cv2.inRange(cv2.cvtColor(img, cv2.COLOR_BGR2HSV), lo, (85, 255, 255))

def green_quads(img):
    g = cv2.morphologyEx(green(img, (40, 90, 90)), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(g)
    out = []
    for i in range(1, n):
        if st[i][4] < 3000: continue
        c = max(cv2.findContours((lab == i).astype(np.uint8) * 255, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)
        box = cv2.boxPoints(cv2.minAreaRect(c)).astype(np.float32)
        s, d = box.sum(1), box[:, 0] - box[:, 1]
        out.append((st[i][0], np.float32([box[s.argmin()], box[d.argmax()], box[s.argmax()], box[d.argmin()]])))
    return [q for _, q in sorted(out, key=lambda t: t[0])], g

class Photo:
    """A template photo with its screens: put chat pages on the screens and return the composite."""
    def __init__(self, path, SC, quads=None, modes=None, phone_flags=None):
        img = cv2.imread(path)
        self.H0, self.W0 = img.shape[:2]; self.SC = SC
        qs, g = green_quads(img)
        self.quads = [np.float32(q) for q in quads] if quads else qs
        self.modes = modes or ["green"] * len(self.quads)
        self.phone = phone_flags or [False] * len(self.quads)
        big = cv2.resize(img, None, fx=SC, fy=SC, interpolation=cv2.INTER_CUBIC)
        b_, g_, r_ = cv2.split(big.astype(np.int16)); g_ = np.minimum(g_, np.maximum(r_, b_) + 6)   # green spill
        self.base = cv2.merge([b_, g_, r_]).clip(0, 255).astype(np.uint8)
        gB = cv2.resize(g, None, fx=SC, fy=SC); gB = cv2.dilate(gB, np.ones((3, 3), np.uint8))
        self.alpha = []
        for q, m in zip(self.quads, self.modes):
            qm = np.zeros(gB.shape, np.uint8); cv2.fillPoly(qm, [np.int32(q * SC)], 255, cv2.LINE_AA)
            if m == "green": a = cv2.bitwise_and(gB, cv2.dilate(qm, np.ones((9, 9), np.uint8)))
            elif m == "poly+green": a = cv2.bitwise_or(qm, cv2.bitwise_and(gB, cv2.dilate(qm, np.ones((25, 25), np.uint8))))
            else: a = qm
            self.alpha.append((cv2.GaussianBlur(a, (3, 3), 0).astype(np.float32) / 255)[..., None])

    def sizes(self):
        out = []
        for q, ph in zip(self.quads, self.phone):
            wq, hq = np.linalg.norm(q[1] - q[0]), np.linalg.norm(q[3] - q[0])
            k = 1125 / wq if ph else 4
            out.append((int(wq * k), int(hq * k)))
        return out

    def compose(self, shots):
        out = self.base.astype(np.float32)
        for q, a, scr in zip(self.quads, self.alpha, shots):
            Hs, Ws = scr.shape[:2]
            M = cv2.getPerspectiveTransform(np.float32([[0, 0], [Ws, 0], [Ws, Hs], [0, Hs]]), q * self.SC)
            w = cv2.warpPerspective(scr, M, (out.shape[1], out.shape[0]), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
            out = out * (1 - a) + w * a
        return out.astype(np.uint8)

class Hand:
    """Phone in hand: the photo is straightened and the phone body redrawn upright; fingers stay in front."""
    def __init__(self):
        HW, HH = 1152, 1728; B = self.SC = 2
        hand = cv2.imread(A("phone-in-hand.png"))
        hand = cv2.warpAffine(hand, cv2.getRotationMatrix2D((487, 847), -9.33, 1.0), (HW, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT101)
        h0 = cv2.resize(hand, (HW * B, HH * B), interpolation=cv2.INTER_CUBIC)
        self.H0, self.W0 = HH, HW
        hsv = cv2.cvtColor(h0, cv2.COLOR_BGR2HSV)
        g = cv2.morphologyEx(cv2.inRange(hsv, (40, 60, 60), (85, 255, 255)), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        dark = cv2.inRange(hsv, (0, 0, 0), (180, 255, 70))
        _, lab = cv2.connectedComponents(cv2.bitwise_or(dark, g))
        gl = np.bincount(lab[g > 0]); gl[0] = 0
        body = (lab == int(np.argmax(gl))).astype(np.uint8) * 255
        cnts, _ = cv2.findContours(body, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        hull = np.zeros_like(body); cv2.fillPoly(hull, [cv2.convexHull(max(cnts, key=cv2.contourArea))], 255)
        x0, y0, bw, bh = cv2.boundingRect(hull); x1, y1 = x0 + bw, y0 + bh
        def rr(a0, b0, a1, b1, r):
            m = np.zeros(body.shape, np.uint8)
            cv2.rectangle(m, (a0 + r, b0), (a1 - r, b1), 255, -1); cv2.rectangle(m, (a0, b0 + r), (a1, b1 - r), 255, -1)
            for cx, cy in ((a0 + r, b0 + r), (a1 - r, b0 + r), (a1 - r, b1 - r), (a0 + r, b1 - r)): cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
            return cv2.GaussianBlur(m, (3, 3), 0).astype(np.float32) / 255
        R0, BZ = 50 * B, 15 * B
        outer = rr(x0, y0, x1, y1, R0); rim = rr(x0 + 2 * B, y0 + 2 * B, x1 - 2 * B, y1 - 2 * B, R0 - 2 * B)
        sx0, sy0, sx1, sy1 = x0 + BZ, y0 + BZ, x1 - BZ, y1 - BZ
        scr = rr(sx0, sy0, sx1, sy1, R0 - BZ)
        self.dst = np.float32([[sx0, sy0], [sx1, sy0], [sx1, sy1], [sx0, sy1]])
        skin = cv2.inRange(hsv, (0, 45, 90), (28, 255, 255)) | cv2.inRange(hsv, (165, 45, 90), (180, 255, 255))
        fg = cv2.bitwise_and(skin, cv2.bitwise_not(g)); fg[:, : (x0 + x1) // 2] = 0; fg[: (y0 + y1) // 3, :] = 0
        fg = cv2.morphologyEx(cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        fga = cv2.GaussianBlur(fg, (5, 5), 0).astype(np.float32)[..., None] / 255
        b_, g_, r_ = cv2.split(h0.astype(np.int16)); g_ = np.minimum(g_, np.maximum(r_, b_) + 4)
        clean = cv2.merge([b_, g_, r_]).clip(0, 255).astype(np.float32)
        base = h0.astype(np.float32); o, ri = outer[..., None], rim[..., None]
        ph = np.full_like(base, (58, 54, 50)) * (1 - ri) + np.full_like(base, (16, 15, 14)) * ri
        base = base * (1 - o) + ph * o
        self.base = base * (1 - fga) + clean * fga
        self.mask = scr[..., None] * (1 - fga)
        ys, xs = np.nonzero((fg > 0) & (scr > 0.5))
        SW, SH = sx1 - sx0, sy1 - sy0
        self.W, self.H = 1125, int(1125 * SH / SW)
        self.dodge = ((int((xs.min() - sx0) / SW * self.W) - 20, int((ys.min() - sy0) / SH * self.H) - 25, int((ys.max() - sy0) / SH * self.H) + 25)
                      if len(xs) else None)
        self.phone = [True]

    def sizes(self): return [(self.W, self.H)]

    def compose(self, shots):
        scr = shots[0]; Hs, Ws = scr.shape[:2]
        M = cv2.getPerspectiveTransform(np.float32([[0, 0], [Ws, 0], [Ws, Hs], [0, Hs]]), self.dst)
        w = cv2.warpPerspective(scr, M, (self.base.shape[1], self.base.shape[0]), flags=cv2.INTER_AREA).astype(np.float32)
        return (self.base * (1 - self.mask) + w * self.mask).astype(np.uint8)


# ---------------------------------------------------------------- slide pages
# where each photo sits on the slide: layout, photo scale (photo px -> slide px), background offset, top of photo
PLACE = {
    "Phone in hand":  dict(layout="side", sc=1.55, ox=int(760 - 487 * 1.55) - 380, oy=int(662 - 847 * 1.55)),
    "Take a picture": dict(layout="side", sc=1.75, ox=int(1062 - 715 * 1.75) - 380, oy=int(640 - 485 * 1.75)),
    "Two monitors":   dict(layout="top", sc=1.20, top=430, ox=-109, oy=-583),
    "Phone + laptop": dict(layout="top", sc=1.50, top=400, ox=-15, oy=-int(262 * 1.5)),
    "Laptop":         dict(layout="top", sc=2.15, top=420, ox=int(540 - 372 * 2.15), oy=-int(320 * 2.15)),
}

CSS = f'''*{{box-sizing:border-box;margin:0;padding:0}} body{{font-family:Inter,'Liberation Sans',sans-serif}}
#s{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{NAVY};color:#fff}}
.logo{{display:flex;align-items:center;gap:16px}} .logo img{{width:76px;height:76px}}
.wm{{font-size:47px;letter-spacing:-1px}} .wm span{{color:#C9DAE8}} .wm b{{font-weight:700}}
.tl{{margin-top:12px;font-size:23px;font-weight:700;color:#C9DAE8;display:inline-block;transform:scaleY(1.35);transform-origin:left top;margin-bottom:8px}}
.lab{{font-size:22px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:#C9DAE8}}
.h1,.h2{{font-weight:800;line-height:1.1;letter-spacing:-.8px}} .h2{{color:#9FB6CC}}
.bd{{line-height:1.35;color:#E3EEF7}}
.dtl{{font-size:32px;font-weight:800;color:#F2A900;line-height:1.16}} .scc{{font-size:27px;font-weight:800;margin-top:8px;white-space:nowrap}}
.hook{{font-size:34px;font-weight:800;line-height:1.12}} .url{{font-size:22px;font-weight:700;color:#C9DAE8}}'''

FIT = '''<script>(function(){var t=document.getElementById('txt'),lim=document.getElementById('lim'),n=0;
function px(el){return parseFloat(getComputedStyle(el).fontSize)}
while(n++<40&&t.getBoundingClientRect().bottom>lim.getBoundingClientRect().top-24){
 for(var el of t.querySelectorAll('.h1,.h2,.bd'))el.style.fontSize=(px(el)-(el.classList.contains('bd')?1:2))+'px';}
document.body.dataset.fit=(t.getBoundingClientRect().bottom>lim.getBoundingClientRect().top-10)?0:1;})();</script>'''

def logo():
    return (f'<div class="logo"><img src="file://{ICON}"><div class="wm"><span>Pro</span><b>Simulo</b></div></div>'
            f'<div class="tl">Your AI. Your data. Your way.</div>')

def slide_page(st, i, s, comp, W0):
    P = PLACE[s["template"]]; first, last = i == 1, i == 5
    scc = first or last
    url = st["link"] if last else "prosimulo.ai"
    lab = f'<div class="lab">{e(s["label"])}</div>' if s.get("label") and not first else ""
    bg = f"background:url(file://{comp}) no-repeat;background-size:{int(W0 * P['sc'])}px auto;background-position:{P['ox']}px {P['oy']}px"
    if P["layout"] == "side":
        bd = "".join(f'<p class="bd">{e(x)}</p>' for x in s["body"])
        dtl = f'<div class="dtl" style="margin-top:16px">A database<br>you can talk to.</div><div class="scc">{SCC}</div>' if scc else ""
        return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}
.ph{{position:absolute;left:380px;top:0;right:0;bottom:0;{bg}}}
.fade{{position:absolute;left:380px;top:0;bottom:0;width:150px;background:linear-gradient(to right,{NAVY},rgba(11,31,51,0))}}
.col{{position:absolute;left:56px;top:56px;width:340px;bottom:56px}}
#txt .lab{{margin-top:56px}} .h1{{margin-top:{64 if first else 20}px;font-size:{50 if first else 46}px}} .h2{{margin-top:10px;font-size:{50 if first else 46}px}}
.rule{{width:72px;height:5px;background:#9FB6CC;margin:32px 0 24px}} .bd{{font-size:28px;margin-bottom:16px}}
#lim{{position:absolute;left:0;bottom:0;width:100%}} .url{{display:flex;justify-content:space-between;margin-top:22px}}
</style></head><body><div id="s"><div class="ph"></div><div class="fade"></div>
<div class="col"><div id="txt">{logo()}{lab}<div class="h1">{e(s["h1"])}</div><div class="h2">{e(s["h2"])}</div>
<div class="rule"></div>{bd}{dtl}</div>
<div id="lim"><div class="hook">AI forgets.<br>Don’t let it.</div><div class="url"><span>{e(url)}</span><span>{i}/5</span></div></div>
</div></div>{FIT}</body></html>'''
    top = P["top"]
    left = (f'<div><div class="dtl">A database you can talk to.</div><div class="scc">{SCC}</div></div>' if scc else "<div></div>")
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}
.ph{{position:absolute;left:0;right:0;top:{top}px;bottom:0;{bg.replace(f"{P['oy']}px", f"{P['oy']}px")}}}
.fadeT{{position:absolute;left:0;right:0;top:{top}px;height:110px;background:linear-gradient({NAVY},rgba(11,31,51,0))}}
.fadeB{{position:absolute;left:0;right:0;bottom:0;height:290px;background:linear-gradient(rgba(11,31,51,0),{NAVY} 62%)}}
#txt{{position:absolute;left:56px;right:56px;top:52px}} #txt .lab{{margin-top:30px}}
.h1{{margin-top:{40 if first else 12}px;font-size:54px;letter-spacing:-1px}} .h2{{font-size:54px;letter-spacing:-1px}}
.bd{{margin-top:16px;font-size:28px}}
#lim{{position:absolute;left:0;right:0;top:{top + 70}px;height:1px}}
.ft{{position:absolute;left:56px;right:56px;bottom:46px;display:flex;justify-content:space-between;align-items:flex-end}} .r{{text-align:right}} .r .url{{margin-top:10px}}
</style></head><body><div id="s"><div class="ph"></div><div class="fadeT"></div><div class="fadeB"></div><div id="lim"></div>
<div id="txt">{logo()}{lab}<div class="h1">{e(s["h1"])}</div><div class="h2">{e(s["h2"])}</div><div class="bd">{e(" ".join(s["body"]))}</div></div>
<div class="ft">{left}<div class="r"><div class="hook">AI forgets.<br>Don’t let it.</div><div class="url">{e(url)} · {i}/5</div></div></div>
</div>{FIT}</body></html>'''


# ---------------------------------------------------------------- main
def photos():
    return {
        "Phone in hand": Hand(),
        "Two monitors": Photo(A("two-monitors.png"), 2,
                              quads=[[[98, 607.6], [513, 618.8], [513, 897.7], [101.5, 914]], [[531, 618], [984, 610.5], [984, 910.5], [531, 898]]],
                              modes=["poly", "poly+green"]),
        "Phone + laptop": None, "Take a picture": None, "Laptop": None,
    }

def build_photos():
    P = photos()
    pl = Photo(A("phone-laptop.png"), 3, phone_flags=[False, True])
    pl.quads[0] = np.float32([[68.4, 321.0], [401.8, 301.2], [427.1, 498.3], [97.3, 543.6]])
    pl.__init__(A("phone-laptop.png"), 3, quads=[pl.quads[0], pl.quads[1]], phone_flags=[False, True])
    P["Phone + laptop"] = pl
    P["Take a picture"] = Photo(A("take-a-picture.png"), 3, phone_flags=[True])
    P["Laptop"] = Photo(A("laptop.png"), 3)
    return P

def main():
    args = sys.argv[1:]
    only_check = args and args[0] == "--check"
    if only_check: args = args[1:]
    out, files = (None, args) if only_check else (args[0], args[1:])
    pk = picks()
    stories, bad = [], []
    for f in files:
        st = json.load(open(f)); errs = check(st, pk)
        (bad.extend(errs) if errs else stories.append(st))
    for x in bad: print("FAIL", x)
    if only_check:
        print(f"{len(files) - len({b.split(':')[0] for b in bad})}/{len(files)} stories pass"); sys.exit(1 if bad else 0)
    from playwright.sync_api import sync_playwright
    P = build_photos(); report = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch(**({"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else
                                  {"executable_path": "/usr/bin/google-chrome"} if os.path.exists("/usr/bin/google-chrome") else {}))
        tmp = os.path.join(out, "_work"); os.makedirs(tmp, exist_ok=True)
        for st in stories:
            sid = st["id"]; d = os.path.join(out, sid); os.makedirs(d, exist_ok=True)
            for i, s in enumerate(st["slides"], 1):
                ph = P[s["template"]]; shots = []
                for k, ((w, h), items) in enumerate(zip(ph.sizes(), s["screens"])):
                    f = f"{tmp}/{sid}-{i}-{k}.html"
                    open(f, "w").write(chat(items, w, h, ph.phone[k], getattr(ph, "dodge", None) if s["template"] == "Phone in hand" else None))
                    pg = b.new_page(viewport={"width": w, "height": h}); pg.goto("file://" + f); pg.wait_for_timeout(120)
                    if pg.evaluate("document.body.dataset.over") == "1": report.setdefault(sid, []).append(f"slide {i} screen {k+1}: chat does not fit")
                    pg.screenshot(path=f[:-5] + ".png"); pg.close()
                    shots.append(cv2.imread(f[:-5] + ".png"))
                comp = f"{tmp}/{sid}-{i}.jpg"
                cv2.imwrite(comp, ph.compose(shots), [cv2.IMWRITE_JPEG_QUALITY, 92])
                f = f"{tmp}/{sid}-{i}.html"; open(f, "w").write(slide_page(st, i, s, comp, ph.W0))
                pg = b.new_page(viewport={"width": 1080, "height": 1350}); pg.goto("file://" + f); pg.wait_for_timeout(150)
                if pg.evaluate("document.body.dataset.fit") == "0": report.setdefault(sid, []).append(f"slide {i}: headline does not fit")
                pg.locator("#s").screenshot(path=f"{d}/{sid}-c{i}.png"); pg.close()
            print("built", sid, flush=True)
        b.close()
    for k, v in report.items(): print("WARN", k, "; ".join(v))
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
