import json,os,sys
sys.path.insert(0,'work')
from scenes import SC
from PIL import Image
SRC=[
('國健署防跌手冊','國民健康署《長者防跌妙招手冊（民眾版）》110 年版：居家環境檢核表、防跌習慣提醒表（臺南市政府衛生局轉載）','https://health.tainan.gov.tw/warehouse/7741A91C-2727-4B60-8B0D-CC987424F304/F_1767318391946e.pdf'),
('國健署居家防跌 5 妙招','衛生福利部國民健康署新聞稿：居家防跌 5 妙招','https://www.mohw.gov.tw/cp-16-61413-1.html'),
('國健署居家環境 3 部曲','衛生福利部國民健康署新聞稿：超過 3 成的長者常在臥室、客廳跌倒（照明、防滑、扶手）','https://www.mohw.gov.tw/fp-16-70698-1.html'),
('預防電器火災','臺中市政府經濟發展局〈預防電器火災〉宣導資料','https://www.economic.taichung.gov.tw/media/1181585/11401-預防電器火災.pdf'),
('消防署電暖器提醒','TVBS 新聞網報導內政部消防署電暖器、熱水器安全提醒（2026 年 12 月）','https://news.tvbs.com.tw/life/4068289'),
('食藥署用藥五不','衛生福利部食品藥物管理署：正確用藥五不原則','https://www.mohw.gov.tw/cp-16-76169-1.html'),
('國健署藥品保存三不','衛生福利部國民健康署：夏天保存藥品有三不','https://www.mohw.gov.tw/cp-16-71194-1.html'),
('食藥署藥品存放','衛生福利部：藥品避光、避濕、避熱，內服與外用分開','https://www.mohw.gov.tw/cp-16-25133-1.html'),
('兒童居家安全手冊','國民健康署《兒童居家安全環境檢視手冊》（臺中市豐原區衛生所轉載）','https://www.fengyuanphc.taichung.gov.tw/media/227269/兒童居家安全檢視-1.pdf'),
('消防局一氧化碳五要','臺中市政府消防局：防範一氧化碳中毒五要','https://www.taichung.gov.tw/media/203293/7112315153014.pdf'),
('漂白水混用案例','高雄市政府勞工局勞動檢查處工安快訊：漂白水與鹽酸混合產生氯氣','https://wrb.kcg.gov.tw/FileDownLoad/FileUpload/20191118064959151193.pdf'),
('一氧化碳防範須知','防範一氧化碳中毒須知（基隆地檢署轉載防火宣導）','https://www.klc.moj.gov.tw/media/143952/91816230587.pdf'),
('消防局熱水器提醒','聯合新聞網報導高雄市消防局熱水器安裝五要與陽台通風提醒','https://udn.com/news/story/7320/9260371'),
('一般安全原則','「一般安全原則」：依居家安全常理撰寫，沒有對應單一文件，帶領者可依現場情況調整',''),
]
GUIDE='''<h2>帶領說明</h2>
<h3>一張圖大約 10 分鐘</h3><ul><li>先讓大家安靜看 30 秒，再問「你看到什麼？」</li><li>請長輩用說的、用指的都可以，由帶領者幫忙點。</li><li>找到一個就開說明卡，先問「為什麼危險？」再唸答案。</li><li>全部找完，按「看正確做法」，左右拉動圖片比較改善前後。</li><li>最後按「聊一聊」，把話題帶回自己家。</li></ul>
<h3>找不到的時候</h3><ul><li>按一次「給個提示」會出現一句線索，再按一次會把範圍照亮。</li><li>還是找不到就按「公布答案」。紅圈是大家找到的，土黃色虛線圈是公布的。</li></ul>
<h3>依對象調整</h3><ul><li>能力較好：先不給提示，請他說出兩種改善方法。</li><li>需要多一點協助：直接用第二層提示，兩個選一個問。</li><li>居家一對一：選和他家最像的空間，看完一起走一遍家裡。</li></ul>
<h3>說話小提醒</h3><ul><li>長輩說出圖上沒標的地方，也請他說說理由，常常很有道理。</li><li>談到自己家時，先肯定他已經做到的，再一起挑一件最容易改的。</li></ul>
<h3>操作</h3><ul><li>點任何一塊文字可以放大到整個畫面。</li><li>「放大圖片」適合投影；鍵盤左右鍵可以換張，Esc 可以返回。</li></ul>'''
os.makedirs('img',exist_ok=True)
out=[]
for s in SC:
    raw=f"work/raw/{s['id']}.jpg"
    if not os.path.exists(raw): print('missing',raw);continue
    a,b=f"img/{s['id']}.webp",f"img/{s['id']}_s.webp"
    if not os.path.exists(a) or os.path.getmtime(a)<os.path.getmtime(raw):
        im=Image.open(raw).convert('RGB');im.resize((1920,1080),Image.LANCZOS).save(a,quality=84,method=6);im.resize((640,360),Image.LANCZOS).save(b,quality=80,method=6)
    ro=f"work/raw/{s['id']}_ok.jpg";c=f"img/{s['id']}_ok.webp"
    if not os.path.exists(ro): print('missing',ro);continue
    if not os.path.exists(c) or os.path.getmtime(c)<os.path.getmtime(ro): Image.open(ro).convert('RGB').resize((1920,1080),Image.LANCZOS).save(c,quality=84,method=6)
    pc=lambda r:[round(r[0]/13.76,2),round(r[1]/7.74,2),round(r[2]/13.76,2),round(r[3]/7.74,2)]
    t={k:v for k,v in s.items() if k!='spots'}
    t['spots']=[{**p,'ring':pc(p['ring']),'ok':pc(p['ok']),'hit':[pc(h) for h in p['hit']]} for p in s['spots']]
    out.append(t)
D=dict(scenes=out,sources=[dict(s=a,t=b,u=c) for a,b,c in SRC],guide=GUIDE)
open('index.html','w').write(open('src.html').read().replace('__DATA__',json.dumps(D,ensure_ascii=False)))
print(len(out),'scenes',sum(len(s['spots']) for s in out),'spots',os.path.getsize('index.html')//1024,'KB',sum(os.path.getsize('img/'+f) for f in os.listdir('img'))//1024,'KB img')
