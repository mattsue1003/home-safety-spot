# 擦掉寒流兩張圖檯燈上方、從天花板垂下來的多餘細線
import cv2,numpy as np
for f,(x0,x1,y0,y1) in {'s10':(545,563,0,115),'s10_ok':(0,0,0,0)}.items():
    p=f'raw/{f}.jpg';a=cv2.imread(p);k=a.shape[1]/1376;print(f,a.shape)
    if f=='s10_ok':
        k=a.shape[1]/2688; # 線在 (1084,5)-(1084,216)
        b=[1000/1,1180/1,0,217]; x0,x1,y0,y1=[int(v) for v in (1078,1091,0,217)]
    else: x0,x1,y0,y1=[int(v*k) for v in (x0,x1,y0,y1)]
    r=a[y0:y1,x0:x1].astype(int).sum(2);bg=cv2.blur(a,(61,1))[y0:y1,x0:x1].astype(int).sum(2)
    m=np.zeros(a.shape[:2],np.uint8);m[y0:y1,x0:x1]=((bg-r)>45)*255;m=cv2.dilate(m,np.ones((9,9),np.uint8))
    print((m>0).sum());cv2.imwrite(p,cv2.inpaint(a,m,7,cv2.INPAINT_TELEA),[cv2.IMWRITE_JPEG_QUALITY,96])
