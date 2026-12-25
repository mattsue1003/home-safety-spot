# 立體書共用範本：兩個找碴教案的 build.py 都呼叫 render()
import json,os
H=os.path.dirname(os.path.abspath(__file__))
def render(data,cfg,t):
    s=open(H+'/head.html').read()+open(H+'/tail.html').read()
    for k,v in t.items(): s=s.replace('{{'+k+'}}',v)
    assert '{{' not in s,s[s.index('{{'):][:40]
    return s.replace('__CFG__',json.dumps(cfg,ensure_ascii=False)).replace('__DATA__',json.dumps(data,ensure_ascii=False))
