import json,sys,html
import cv2,numpy as np
from playwright.sync_api import sync_playwright
cfg=json.load(open(sys.argv[1])); sid=cfg["id"]; out=f"/home/claude/slides/{sid}"
FONT="'Helvetica Now','Helvetica','Arial','Liberation Sans',sans-serif"
HEAD=f'''<div class="top"><div style="display:flex;align-items:center;gap:18px"><img src="file:///home/claude/slides/icon_dark.svg" style="width:84px;height:84px"><div class="wm"><span>Pro</span><b>Simulo</b></div></div><div class="tag">{cfg["tag"]}</div></div>'''
FOOT=f'''<div class="foot"><span>Your information. Your AI. Your control.</span><span class="u">{cfg["link"]}</span></div>'''
CSS=f'''*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:{FONT}}}
.slide{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#F4F7FA}}
.top{{position:absolute;top:0;left:0;right:0;height:120px;background:#0B1F33;display:flex;align-items:center;justify-content:space-between;padding:0 64px;z-index:3}}
.wm{{color:#fff;font-size:44px;letter-spacing:-.9px}}.wm b{{font-weight:700}}.wm span{{font-weight:400;color:#C9DAE8}}
.tag{{color:#9FB6CC;font-weight:700;font-size:24px;letter-spacing:3px;text-transform:uppercase}}
.foot{{position:absolute;bottom:0;left:0;right:0;height:110px;background:#0B1F33;color:#C9DAE8;display:flex;align-items:center;justify-content:space-between;padding:0 56px;font-size:25px;white-space:nowrap}}
.foot .u{{color:#fff;font-weight:700}}
h1{{color:#123A5A;font-weight:700;letter-spacing:-1px;line-height:1.08}}.sub{{color:#6F8CA3}}
.label{{font-size:24px;color:#6F8CA3;font-weight:700;letter-spacing:1px;margin-bottom:28px}}
.who{{font-size:26px;font-weight:700;color:#6F8CA3;margin:0 0 12px 8px}}
.bubble{{border-radius:36px;padding:40px 46px;font-size:44px;line-height:1.3;max-width:880px}}
.me{{background:#123A5A;color:#fff;margin-left:auto;border-bottom-right-radius:8px}}
.ai{{background:#fff;color:#123A5A;border:2px solid #9FB6CC;border-bottom-left-radius:8px;font-size:36px}}.ai li{{margin:0 0 18px 30px}}
.small{{font-size:26px;color:#6F8CA3;margin-top:26px}}'''
def page(body): return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'
# 1. camera screen with viewfinder
if 'screen_html' in cfg:
    open(f'{out}_cam.html','w').write(cfg['screen_html'])
else:
    cam=open('/home/claude/slides/camscreen.html').read()
    s=cam.index('<svg'); e=cam.index('</svg>')+6
    vf=f'<svg style="position:absolute;left:0;top:318px" width="1125" height="1500" viewBox="0 0 1125 1500">{cfg["viewfinder_svg"]}</svg>'
    open(f'{out}_cam.html','w').write(cam[:s]+vf+cam[e:])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1125,"height":2436}); pg.goto(f"file://{out}_cam.html"); pg.wait_for_timeout(300); pg.screenshot(path=f"{out}_cam.png")
    im=cv2.imread('/home/claude/slides/hand.png'); scr=cv2.imread(f"{out}_cam.png")
    m=cv2.inRange(cv2.cvtColor(im,cv2.COLOR_BGR2HSV),(45,120,120),(80,255,255))
    dst=np.float32([[283,544.9],[583.3,495.6],[690.7,1149.8],[390.4,1199.1]]); H,W=scr.shape[:2]
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),dst)
    warp=cv2.warpPerspective(scr,M,(im.shape[1],im.shape[0]))
    mk=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),np.uint8)),(3,3),0).astype(float)/255
    cv2.imwrite(f"{out}_hand.png",(im*(1-mk[...,None])+warp*mk[...,None]).astype(np.uint8))
    c=cfg["card"]
    s1=f'''<div class="slide" id="s">{HEAD}
 <div style="position:absolute;top:120px;left:0;width:1080px;height:1120px;background:url(file://{out}_hand.png) no-repeat;background-size:1240px auto;background-position:-40px -330px"></div>
 <div style="position:absolute;top:160px;left:48px;background:rgba(255,255,255,.93);border-radius:24px;padding:26px 34px;z-index:2;max-width:760px"><h1 style="font-size:58px">{cfg["h1a"]}<br><span class="sub">{cfg["h1b"]}</span></h1></div>
 <div style="position:absolute;right:28px;top:{cfg.get("card_top",372)}px;width:400px;background:#fff;border-radius:26px;box-shadow:0 18px 50px rgba(0,0,0,.35);padding:28px 30px;z-index:2">
  <div style="font-size:18px;font-weight:700;color:#6F8CA3;letter-spacing:2px">{c["k"]}</div><div style="font-size:27px;font-weight:700;color:#123A5A;margin-top:12px">{c["t"]}</div>
  <div style="font-size:22px;color:#123A5A;margin-top:8px;line-height:1.35">{c["d"]}</div>
  <div style="display:flex;gap:10px;margin-top:20px"><div style="background:#123A5A;color:#fff;font-weight:700;font-size:21px;border-radius:28px;padding:12px 20px">Confirm</div><div style="border:2px solid #9FB6CC;color:#6F8CA3;font-weight:600;font-size:21px;border-radius:28px;padding:10px 20px">Edit</div><div style="border:2px solid #9FB6CC;color:#6F8CA3;font-weight:600;font-size:21px;border-radius:28px;padding:10px 20px">Cancel</div></div></div>
 <div style="position:absolute;left:0;right:0;bottom:110px;height:130px;background:rgba(18,58,90,.94);display:flex;align-items:center;justify-content:center;gap:34px;z-index:2;color:#fff;font-weight:700;font-size:40px">
  <span><span class="n">1</span>{cfg.get("step1","Snap it.")}</span><span><span class="n">2</span>Confirm it.</span><span><span class="n">3</span><span style="color:#9FB6CC">Forget it.</span></span></div>
 {FOOT}</div>'''.replace('class="n"','style="display:inline-flex;width:52px;height:52px;border-radius:26px;background:#E3EEF7;color:#123A5A;align-items:center;justify-content:center;font-size:30px;margin-right:12px;vertical-align:middle"')
    s2=f'''<div class="slide" id="s">{HEAD}<div style="padding:190px 64px 0">
 <div class="label">EXAMPLE CONVERSATION WITH AN AI CONNECTED TO PROSIMULO</div>
 <h1 style="font-size:64px">{cfg["s2_head"]}</h1>
 <div style="margin-top:110px"><div class="who" style="text-align:right;margin-right:8px">You</div><div class="bubble me">{cfg["question"]}</div></div>
 <div style="margin-top:70px"><div class="who">Your AI</div><div class="bubble ai" style="color:#6F8CA3">{cfg["checking"]}</div></div></div>{FOOT}</div>'''
    lis=''.join(f'<li><b>{a}:</b> {b_}</li>' for a,b_ in cfg["answer"])
    s3=f'''<div class="slide" id="s">{HEAD}<div style="padding:180px 64px 0">
 <div class="label">EXAMPLE CONVERSATION WITH AN AI CONNECTED TO PROSIMULO</div><div class="who">Your AI</div>
 <div class="bubble ai"><ul>{lis}</ul></div><div class="small">{cfg.get("note","")}</div>
 <h1 style="font-size:60px;margin-top:56px">ProSimulo gives your AI<br><span class="sub">a memory you control.</span></h1></div>{FOOT}</div>'''
    for i,body in ((1,s1),(2,s2),(3,s3)):
        open(f"{out}_s{i}.html","w").write(page(body)); pg=b.new_page(viewport={"width":1080,"height":1350}); pg.goto(f"file://{out}_s{i}.html"); pg.wait_for_timeout(500)
        pg.locator("#s").screenshot(path=f"{out}-{i}.png")
    b.close()
print("built",sid)
