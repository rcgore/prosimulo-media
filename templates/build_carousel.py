import json,sys
import cv2,numpy as np
from playwright.sync_api import sync_playwright
cfg=json.load(open(sys.argv[1])); sid=cfg["id"]; out=f"/home/claude/slides/{sid}"
FONT="'Helvetica Now','Helvetica','Arial','Liberation Sans',sans-serif"
SCALE=cfg.get("scale",1.6); HW,HH=1152,1728
PH_TOP=cfg.get("ph_top",300)
OFFX=int(560-487*SCALE); OFFY=int(cfg.get("cy",430)-847*SCALE)
def phone(body,title=None,fs=58):
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>
<div style="width:1125px;height:2436px;background:#fff;font-family:-apple-system,'Helvetica Neue',Arial,'Liberation Sans',sans-serif;position:relative;overflow:hidden">
 <div style="height:150px;display:flex;align-items:flex-end;padding:0 70px 20px;font-size:44px;font-weight:600;color:#000"><span>{cfg.get("clock","4:47")}</span></div>
 <div style="height:140px;border-bottom:2px solid #eee;display:flex;align-items:center;justify-content:center;font-size:48px;font-weight:600;color:#111">{title or cfg["chat_title"]}</div>
 <div style="padding:60px 70px;display:flex;flex-direction:column;gap:44px;font-size:{fs}px;line-height:1.34">{body}</div>
</div></body></html>'''
def steps(active):
    # step2/step3 optional; defaults keep existing carousels unchanged
    labels=[cfg.get("step1","Chat it."),cfg.get("step2","Confirm it."),cfg.get("step3","Forget it.")]
    out=[]
    for i,l in enumerate(labels,1):
        on=(i==active)
        circ=f'<span style="display:inline-flex;width:52px;height:52px;border-radius:26px;background:{"#E3EEF7" if on else "transparent"};border:2px solid {"#E3EEF7" if on else "#6F8CA3"};color:{"#123A5A" if on else "#9FB6CC"};align-items:center;justify-content:center;font-size:30px;margin-right:12px;vertical-align:middle;box-sizing:border-box">{i}</span>'
        out.append(f'<span style="color:{"#fff" if on else "#6F8CA3"}">{circ}{l}</span>')
    return "".join(out)
CSS=f'''*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:{FONT}}}
.slide{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#F4F7FA}}
.top{{position:absolute;top:0;left:0;right:0;height:120px;background:#0B1F33;display:flex;align-items:center;justify-content:space-between;padding:0 64px;z-index:3}}
.wm{{color:#fff;font-size:44px;letter-spacing:-.9px}}.wm b{{font-weight:700}}.wm span{{font-weight:400;color:#C9DAE8}}
.tag{{color:#9FB6CC;font-weight:700;font-size:24px;letter-spacing:3px;text-transform:uppercase}}
.foot{{position:absolute;bottom:0;left:0;right:0;height:110px;background:#0B1F33;color:#C9DAE8;display:flex;align-items:center;justify-content:space-between;padding:0 56px;font-size:25px;white-space:nowrap;z-index:3}}
.foot .u{{color:#fff;font-weight:700}}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    im=cv2.imread('/home/claude/slides/hand.png')
    m=cv2.inRange(cv2.cvtColor(im,cv2.COLOR_BGR2HSV),(45,120,120),(80,255,255))
    mk=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),np.uint8)),(3,3),0).astype(float)/255
    dst=np.float32([[283,544.9],[583.3,495.6],[690.7,1149.8],[390.4,1199.1]])
    BIG=2  # render hand composite at 2x for sharpness
    imB=cv2.resize(im,(HW*BIG,HH*BIG),interpolation=cv2.INTER_CUBIC); mkB=cv2.resize(mk,(HW*BIG,HH*BIG))
    n=len(cfg["slides"])
    for i,sl in enumerate(cfg["slides"],1):
        ph=f"{out}_c{i}_phone.html"; open(ph,"w").write(sl["full_html"] if "full_html" in sl else phone(sl["screen"],sl.get("title"),sl.get("fs",58)))
        pg=b.new_page(viewport={"width":1125,"height":2436}); pg.goto("file://"+ph); pg.wait_for_timeout(250); pg.screenshot(path=f"{out}_c{i}_phone.png"); pg.close()
        scr=cv2.imread(f"{out}_c{i}_phone.png"); H,W=scr.shape[:2]
        M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),dst*BIG)
        warp=cv2.warpPerspective(scr,M,(HW*BIG,HH*BIG),flags=cv2.INTER_AREA)
        cv2.imwrite(f"{out}_c{i}_hand.png",(imB*(1-mkB[...,None])+warp*mkB[...,None]).astype(np.uint8))
        SCALE=sl.get("scale",cfg.get("scale",1.6)); PH_TOP=sl.get("ph_top",cfg.get("ph_top",300))
        OFFX=int(560-487*SCALE); OFFY=int(sl.get("cy",cfg.get("cy",430))-847*SCALE)
        strip_fs=sl.get("strip_fs",cfg.get("strip_fs",40))
        strip_gap=sl.get("strip_gap",cfg.get("strip_gap",34))
        strip=f'<span style="color:#fff">{sl["strip_text"]}</span>' if "strip_text" in sl else steps(sl.get("step",0))
        body=f'''<div class="slide" id="s">
<div class="top"><div style="display:flex;align-items:center;gap:18px"><img src="file:///home/claude/slides/icon_dark.svg" style="width:84px;height:84px"><div class="wm"><span>Pro</span><b>Simulo</b></div></div><div class="tag">{i}/{n}</div></div>
<div style="position:absolute;top:{PH_TOP}px;left:0;width:1080px;height:{1240-PH_TOP}px;overflow:hidden;background:url(file://{out}_c{i}_hand.png) no-repeat;background-size:{int(HW*SCALE)}px auto;background-position:{OFFX}px {OFFY}px"></div>
<div style="position:absolute;top:{"140px" if PH_TOP<200 else "120px"};left:{"36px" if PH_TOP<200 else "0"};{"" if PH_TOP<200 else "right:0;"}{"border-radius:22px;box-shadow:0 10px 30px rgba(0,0,0,.25);padding:20px 30px;background:#ffffff;" if PH_TOP<200 else "height:"+str(PH_TOP-120)+"px;background:#fff;padding:0 64px;border-bottom:1px solid #E3EEF7;"}display:flex;flex-direction:column;justify-content:center;z-index:2">
 <div style="font-size:{sl.get("hfs",50)}px;font-weight:700;color:#123A5A;letter-spacing:-.8px;line-height:1.1">{sl["a"]}</div>
 <div style="font-size:{sl.get("hfs",50)}px;font-weight:700;color:#6F8CA3;letter-spacing:-.8px;line-height:1.1;margin-top:4px">{sl.get("b","")}</div></div>
<div style="position:absolute;left:0;right:0;bottom:110px;height:130px;background:rgba(18,58,90,.96);display:flex;align-items:center;justify-content:center;gap:{strip_gap}px;z-index:2;font-weight:700;font-size:{strip_fs}px">{strip}</div>
<div class="foot"><span>Your information. Your AI. Your control.</span><span class="u">{sl.get("link",cfg["link"])}</span></div></div>'''
        hp=f"{out}_c{i}.html"; open(hp,"w").write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
        pg=b.new_page(viewport={"width":1080,"height":1350}); pg.goto("file://"+hp); pg.wait_for_timeout(400)
        pg.locator("#s").screenshot(path=f"{out}-c{i}.png"); pg.close()
    b.close()
print("built",sid,n)
