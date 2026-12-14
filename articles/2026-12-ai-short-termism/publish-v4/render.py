from pathlib import Path
from html import escape
import json,re
root=Path(__file__).resolve().parent
t=json.loads((root.parents[2]/'assets/theme.json').read_text())
title='AI时代，短期主义开始翻身了'
sub='——基于“大睡理论”的技术进步与个体最优决策研究。'.rstrip('。')
orig='# '+title+'\n\n'+sub+'\n\n'+(root.parent/'article-v4.md').read_text().split('\n\n',1)[1]
s=orig.replace('技术进步为后一种行为提供了经济上的理由。','当 AI 有望接手一项具体操作时，后一种做法可能从原来较吃亏的选择，变成更划算的选择。这是本文所说的“翻身”。')
s=s.replace('设一项操作需要十小时才能掌握，这周用得上两次，每次省一小时。本周就能收回两成成本。如果下周有四成把握免去全部训练，等待平均可以少花四小时学习，扣掉本周多做的两小时，净省两小时。','''设一项操作需要十小时才能掌握，这周用得上两次，每次省一小时。本周能收回两成成本。先假定没有提前试用的机会，今天只能在“立即学”和“下周再决定”之间二选一。

如果下周只有一成机会让 AI 接手这项操作，等一周平均只能省下一小时的课，却得多干两小时的活。今天学，反而划算一小时。

现在只改一个条件。假如 AI 接手的可能性从一成升到四成，等一周平均能省下四小时的课。扣掉本周多干的两小时，等待反而划算两小时。

**变的是技术接手这项工作的可能性，同一个人对未来的重视程度丝毫没变。** 当这个可能性跨过两成，原先值得立即投入的事，就值得推迟到下周再决定。旁人看他，似乎越来越没长性。他自己算的，始终是同一笔长远账。''')
s=s.replace('先试再定平均还可以净省 0.7 小时，即四十二分钟。','先试再定平均还可以净省 0.7 小时，即四十二分钟。相较于立即学习，则共省两小时四十二分钟。在这三个选项里，最省时的人反而是今天就动手试了半小时的人。')
s=s.replace('如果临时多来四件同样的工作，提前学习本周能省六小时，直接等待就比立即学习多耗两小时。软件更新的前景丝毫未变，仅仅因为手头的活多了，闹钟就应当往前拨。上述数值均为假设，作用是展示同一个人改变策略所需的条件。','''如果临时多来四件同样的工作，提前学习本周能省六小时，直接等待就比立即学习多耗两小时。即便如此，花半小时先试一次依然值得。只要能准确预知结果，就还有四成机会免去十小时训练，代价是届时多干六小时。与立即学习相比，扣除半小时测试成本，平均仍省 1.1 小时。

以上概率和工时均为假设。这个推演说明决策为什么可能改变。现实中的 AI 更新，究竟改变了哪些工作？''')
s=s.replace('### 5.3 现有实证研究','''把两个案例放在一起，二十四天说明一份学习计划可能多快就值得重看一次，结构化输出则说明重看时具体要查什么。**上次练习时最费力的那一步，今天还需要人来做吗？** 如果新版本只是让作品更漂亮，原来的练习仍可能有用。如果软件已经能直接保证原先靠反复调试才能保证的格式，继续练习同一套补救办法的回报就会下降。

### 5.3 现有实证研究''')
s=s.replace('在特定条件下，可以。一个人考虑的未来越长，需要纳入判断的变化也越多。当另一个人正在把他准备苦练的操作做成一个按钮时，今天就把未来半年的学习计划排满，相当于预先放弃了根据那个人的工作成果重新选择的机会。','''可以。第五章的例子里，眼前都有两小时的手工活要省，课程也始终长达十小时。只顾这周轻松的人，两次都不会学。把下周也算进去的人，第一次选择立即学，第二次却选择等。两人最后都关掉了课件，要辨认谁真正考虑了长远利益，得看条件再变一次时，谁会重新打开它。''')
s=s.replace('如果临时多来四件同样的工作，提前学习本周能省六小时，直接等待就比立即学习多耗两小时。即便如此，花半小时先试一次依然值得。只要能准确预知结果，就还有四成机会免去十小时训练，代价是届时多干六小时。与立即学习相比，扣除半小时测试成本，平均仍省 1.1 小时。','如果临时多来四件同样的工作，提前学习本周能省六小时，直接等待就比立即学习多耗两小时。半小时的测试却仍然值得做。它有四成机会帮人免去十小时训练，扣掉这种情况下多做的六小时工作，以及无论如何都要花的半小时测试时间，平均比立即学习省 1.1 小时。')
s=s.replace('第一次选择立即学，第二次却选择等。','在替代概率为一成时选择立即学，在四成时却选择等。').replace('两人最后都关掉了课件，','在后一种情形下，两人都关掉了课件。').replace('眼前都有两小时的手工活要省','假设不能提前试用，眼前都有两小时的手工活要省')
s=s[:s.index('沿着这个思路')]+'''把这个问题再往前推一步，就有了本文要讨论的“大睡理论”。

> 我睡觉的时候，AI 在进步。
>
> 我学习的时候，AI 也在进步。
>
> 但我学习的速度，远远赶不上 AI 进步的速度。
>
> 那我为什么不多睡一会儿，等 AI 学会了，让它帮我做呢？

乍听之下，这像是给睡懒觉找了个颇有创意的理由。

不过，要替这场懒觉作经济学上的辩护，还得回答一个问题。**就算 AI 很快就能替人做这件事，今天花时间学会它，明天还能得到什么回报？**

假如一个人刚学会读懂一家公司的现金流量表，第二天软件就增加了财报分析功能，他或许正好能用新学的知识检查机器的结论。

'''+s[s.index('如果他花了两小时，终于摸索出'):]
(root/'article.md').write_text(s)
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
