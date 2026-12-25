# 立體書圖層：img/sXX_bg.webp（把人物抹掉的背景）＋ img/sXX_p.webp（人物紙片，白邊）
# 遮罩用 macOS Vision 產生：swiftc -O mask/subject.swift -o /tmp/subject && /tmp/subject mask raw/s01.pv.jpg …
import cv2,numpy as np,glob,sys
from PIL import Image
W,H=1040,585
for i in range(1,13):
    k=f's{i:02d}';a=cv2.resize(cv2.imread(f'raw/{k}.jpg'),(W,H),interpolation=cv2.INTER_AREA);m=np.zeros((H,W),np.uint8)
    for f in glob.glob(f'mask/{k}.pv_*.png'): m=np.maximum(m,cv2.resize(cv2.imread(f,0),(W,H)))
    m[m<40]=0;big=cv2.dilate((m>30).astype(np.uint8)*255,np.ones((9,9),np.uint8))
    s=cv2.inpaint(cv2.resize(a,(W//2,H//2)),cv2.resize(big,(W//2,H//2),interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA);s=cv2.GaussianBlur(cv2.resize(s,(W,H)),(0,0),2)
    g=cv2.GaussianBlur(big,(0,0),2)[...,None]/255.;b=(a*(1-g)+s*g).astype(np.uint8)
    Image.fromarray(b[...,::-1]).save(f'../img/{k}_bg.webp',quality=80,method=6)
    e=cv2.GaussianBlur(cv2.dilate((m>110).astype(np.uint8)*255,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))),(0,0),.8)
    f=m[...,None]/255.;rgb=(a*f+np.array([248,252,253])*(1-f)).astype(np.uint8)
    Image.fromarray(np.dstack([rgb[...,::-1],np.maximum(e,m)])).save(f'../img/{k}_p.webp',quality=84,method=6)
