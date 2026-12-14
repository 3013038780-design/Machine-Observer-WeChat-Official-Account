from pathlib import Path
from html import escape
import json,re
root=Path(__file__).resolve().parent
t=json.loads((root.parents[2]/'assets/theme.json').read_text())
title='AI时代，短期主义开始翻身了'
sub='——基于“大睡理论”的技术进步与个体最优决策研究。'.rstrip('。')
orig='# '+title+'\n\n'+sub+'\n\n'+(root.parent/'article-v4.md').read_text().split('\n\n',1)[1]
import base64
s=(root/'article.md').read_text()
pic=base64.b64encode((root/'skills.png').read_bytes()).decode()
def tag(n,sty,v):
 return f'<{n} style="{sty}">{v}</{n}>'
def fmt(v):
 v=escape(v)
 v=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',lambda m:f'<a href="{m[2]}" style="{t["a"]}">{m[1]}</a>',v)
 v=re.sub(r'\*\*(.+?)\*\*',lambda m:tag('strong',t['strong'],m[1]),v)
 return re.sub(r'\*([^*]+)\*',r'<em style="font-style:italic;">\1</em>',v)
def render(src,nohead=False):
 out=[]
 ref=0
 for v in src.strip().split('\n\n'):
  v=v.strip()
  if not v:continue
  if v.startswith('# '):
   if not nohead:out.append(tag('h1',t['h1'],title))
  elif v==sub:out.append(tag('p','text-align:center;font-size:16px;line-height:1.75;color:#476455;margin:0 0 30px;letter-spacing:0.5px;',sub.replace('技术进步与个体最优决策研究',tag('span','display:inline-block;','技术进步与个体最优决策研究'))))
  elif v.startswith('## '):
   h=v[3:]
   if h.startswith('参考'):ref=1
   if h.startswith('第'):
    i,h=h.split('　',1)
    h=tag('span','font-size:14px;letter-spacing:2px;color:#287A51;',i)+'<br>'+h
   out.append(tag('h2',t['h2'],h))
  elif v.startswith('### '):out.append(tag('h3',t['h3'],v[4:]))
  elif v.startswith('>'):
   q=''.join(tag('p',t['blockquote_p'].replace('#6b6b6b','#254C3B')+'font-size:16px;',fmt(z[2:])) for z in v.splitlines() if z!='>')
   out.append(tag('section',t['blockquote'].replace('15px','16px'),q))
  elif v.startswith('!['):
   out.append(f'<p style="margin:22px 0;"><img alt="换了工具，哪些本事还用得上？" src="data:image/png;base64,{pic}" style="width:100%;max-width:100%;height:auto;display:block;"></p>')
  elif v.startswith('|'):
   rows=[]
   for i,row in enumerate(v.splitlines()):
    if i==1:continue
    key='td' if i else 'th'
    rows.append('<tr>'+''.join(tag(key,t[key].replace('15px','16px')+'line-height:1.75;word-break:break-word;',fmt(cell.strip())) for cell in row.strip('|').split('|'))+'</tr>')
   out.append(tag('table',t['table']+'table-layout:fixed;', '<tbody>'+''.join(rows)+'</tbody>'))
  elif (m:=re.fullmatch(r'\*\*(.+?)\*\*\s*（([1-5])）',v)):
   out.append(tag('p','text-align:center;margin:18px 0;padding:10px 2px;background:#F2F7F3;font-size:16px;line-height:1.75;color:#17633F;',tag('strong',t['strong'],m[1])+'　（'+m[2]+'）'))
  elif ref:
   out.append(tag('p','font-size:14px;line-height:1.75;color:#535D58;overflow-wrap:anywhere;text-align:left;margin:14px 0;',fmt(v)))
   ref+=1
  elif v.startswith('**关键词'):
   out.append(tag('p','font-size:16px;line-height:1.75;background:#F2F7F3;padding:12px;margin:18px 0;',fmt(v)))
  else:out.append(tag('p',t['p']+'font-size:16px;',fmt(v)))
 assert ref==13,ref
 return '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title></head><body style="margin:0;background:#fff;">'+tag('section',t['container']+'max-width:677px;margin:0 auto;padding-bottom:32px;','\n'.join(out))+'</body></html>'
for name,src,nohead in [('135',s,False),('135-body',s,True),('135-original',orig,False)]:
 (root/(name+'.html')).write_text(render(src,nohead))
