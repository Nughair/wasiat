from PIL import Image, ImageDraw, ImageFont
import subprocess, os
W,H=1280,720
F="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
font=ImageFont.truetype(F,26); big=ImageFont.truetype(FB,64); mid=ImageFont.truetype(F,30); mono=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",24)
def card(lines, path, title=None):
    im=Image.new("RGB",(W,H),(250,247,240)); d=ImageDraw.Draw(im); y=170
    if title: d.text((90,y),title,font=big,fill=(20,60,40)); y+=110
    for l in lines: d.text((90,y),l,font=mid,fill=(40,40,40)); y+=48
    im.save(path)
def shot(src, cap, path, crop_h=None, top=0):
    s=Image.open(src).convert("RGB")
    ch=crop_h or min(s.height, 1100)
    s=s.crop((0,top,min(s.width,1280),top+ch))
    area_h=H-96
    r=min(W/s.width, area_h/s.height); s=s.resize((int(s.width*r),int(s.height*r)))
    im=Image.new("RGB",(W,H),(255,255,255)); im.paste(s,((W-s.width)//2,0))
    d=ImageDraw.Draw(im); d.rectangle((0,H-96,W,H),fill=(20,60,40))
    y=H-84
    for l in cap.split("\n"): d.text((30,y),l,font=font,fill=(255,255,255)); y+=36
    im.save(path)
def terminal(lines,cap,path):
    im=Image.new("RGB",(W,H),(18,18,18)); d=ImageDraw.Draw(im); y=40
    for l in lines: d.text((40,y),l,font=mono,fill=(120,230,140) if "PASS" in l or l.startswith("ok") else (220,220,220)); y+=34
    d.rectangle((0,H-96,W,H),fill=(20,60,40)); yy=H-84
    for l in cap.split("\n"): d.text((30,yy),l,font=font,fill=(255,255,255)); yy+=36
    im.save(path)
fr=[]
def add(p,sec): fr.append((p,sec))
card(["An estate that executes itself, on gno.land.","","Lock GNOT. Name your heirs. Check in now and then.","Go silent, and the realm divides it by fara'id","(Islamic inheritance) and pays every heir."],"frames/00.png","Wasiat"); add("frames/00.png",6)
shot("01_home.png","The realm home: how it works, live stats, and one-click transaction links.","frames/01.png",crop_h=900); add("frames/01.png",6)
shot("02_calc.png","No wallet needed: a fara'id calculator in gnoweb. +/- per relative,\nexact fractions, and the verse or rule behind every share.","frames/02.png",crop_h=640); add("frames/02.png",8)
shot("03_awl.png","'Awl: husband + 2 daughters + both parents = 15/12 of the estate,\nso every fixed share is reduced in proportion. Shares always sum to exactly 1.","frames/03.png",crop_h=640); add("frames/03.png",8)
shot("04_estate.png","A live estate: 2400 GNOT, wife, 2 sons, a daughter, mother, and a 10% bequest\nto the village mosque. 'If divided today' shows every payout before it happens.","frames/04.png",crop_h=900); add("frames/04.png",8)
shot("05b_grandpa_missed.png","A second estate with a 10-minute check-in. The owner went silent:\nnow anyone may start a claim.","frames/05.png",crop_h=560); add("frames/05.png",6)
shot("06_grandpa_claim.png","Claim started. The owner still has a grace period (a quarter of the\ncheck-in period) to cancel it just by checking in.","frames/06.png",crop_h=560); add("frames/06.png",6)
shot("07_grandpa_executed.png","Grace period over: Execute paid everyone in one transaction.\nDaughter 1/2, mother 1/6, sister takes the rest with the daughter (ma'al-ghair).","frames/07.png",crop_h=500); add("frames/07.png",8)
tl=[l.strip() for l in open("/tmp/testout.txt") if l.strip()]
terminal(["$ gno test -v ./p/faraid ./r/wasiat",""]+tl,"13 classic fara'id cases + full lifecycle tests: bequest rules, claim cancelled\nby check-in, grace period, exact payouts, owner-only controls.","frames/08.png"); add("frames/08.png",7)
card(["Importable engine: gno.land/p/.../faraid","Realm: gno.land/r/.../wasiat","","github.com/Nughair/wasiat","Built for the Gnome Tavern Hackathon."],"frames/09.png","Wasiat"); add("frames/09.png",5)
with open("frames/list.txt","w") as f:
    for p,s in fr: f.write(f"file '{os.path.abspath(p)}'\nduration {s}\n")
    f.write(f"file '{os.path.abspath(fr[-1][0])}'\n")
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i","frames/list.txt","-vf","fps=30,format=yuv420p","-c:v","libx264","-preset","medium","-crf","20","wasiat_demo.mp4"],check=True)
print("ok", sum(s for _,s in fr),"s")
