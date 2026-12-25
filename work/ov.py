# overlay rings for checking: before | after sheets
import sys;from PIL import Image,ImageDraw
from scenes import SC
def dr(f,rs):
    im=Image.open(f);d=ImageDraw.Draw(im)
    for k,l in enumerate(rs):
        for j,(x,y,a,b) in enumerate(l): d.ellipse((x-a,y-b,x+a,y+b),outline=(220,0,60) if j==0 else (0,90,220),width=5 if j==0 else 2)
        x,y,a,b=l[0];d.text((x-8,y-14),str(k+1),fill=(220,0,60),font_size=34,stroke_width=3,stroke_fill='white')
    return im
ids=sys.argv[2:];S=[s for s in SC if s['id'] in ids];o=Image.new('RGB',(1840,518*len(S)))
for i,s in enumerate(S):
    o.paste(dr(f"raw/{s['id']}.pv.jpg",[[p['ring']]+p['hit'] for p in s['spots']]).resize((920,518)),(0,518*i));o.paste(dr(f"raw/{s['id']}_ok.pv.jpg",[[p['ok']] for p in s['spots']]).resize((920,518)),(920,518*i))
o.save(sys.argv[1],quality=82)
