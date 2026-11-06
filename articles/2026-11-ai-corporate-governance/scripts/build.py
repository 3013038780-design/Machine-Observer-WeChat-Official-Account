#!/usr/bin/env python3
"""确定性构建公众号正文、阅读预览与四张SVG源图。PNG由render-qa.cjs生成。"""
from pathlib import Path
import base64, html, json, re

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
THEME = json.loads((REPO / 'assets/theme.json').read_text())
SOURCES = json.loads((ROOT / 'research/sources.json').read_text())
G, LG, LINE, TEXT, MUTED = '#17633F', '#F2F7F3', '#C7DDCF', '#333333', '#61746A'

def esc(s): return html.escape(str(s), quote=True)
def text(x, y, s, size=30, color=TEXT, weight=400, anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{esc(s)}</text>'
def box(x,y,w,h,lines,fill=LG):
    a=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}"/>'
    for i,line in enumerate(lines): a+=text(x+20,y+38+i*39,line,29)
    return a
def path(d, dashed=False):
    return f'<path d="{d}" fill="none" stroke="{G}" stroke-width="2.2" marker-end="url(#arrow)"'+(' stroke-dasharray="8 7"' if dashed else '')+'/>'
def svg(name,h,title,subtitle,body):
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="720" height="{h}" viewBox="0 0 720 {h}" role="img" aria-labelledby="title desc"><title id="title">{esc(title)}</title><desc id="desc">{esc(subtitle)}</desc><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{G}"/></marker></defs><rect width="720" height="{h}" fill="#FFFFFF"/><g font-family="PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif">{text(24,48,title,34,G,600)}{text(24,89,subtitle,25,MUTED)}{body}</g></svg>'''
    (ROOT/'assets/charts'/f'{name}.svg').write_text(s)

def make_charts():
    b=text(24,155,'OpenAI Group PBC · 经济权益',30,G,600)
    cols=['#17633F','#5E8E72','#B9D1C1']; widths=[174.72,181.44,315.84]; x=24
    for val,w,c in zip([26,27,47],widths,cols):
        b+=f'<rect x="{x}" y="184" width="{w}" height="68" fill="{c}"/>'
        b+=text(x+w/2,229,f'{val}%',33,'#FFFFFF' if val!=47 else G,600,'middle'); x+=w
    for y,num,lab,extra in [(315,'26%','OpenAI Foundation','非营利基金会'),(415,'约27%','微软 Microsoft','重组完成时的披露比例'),(515,'47%','员工＋前员工＋其他投资人','合并披露，无法拆出员工单独比例')]:
        b+=text(24,y,num,34,G,600)+text(180,y,lab,29)+text(180,y+39,extra,25,MUTED)
    b+=text(24,620,'历史快照 ≠ 当前股东表',28,G,600)+text(24,664,'来源：OpenAI《Our structure》；约数按原文保留。',24,MUTED)
    svg('01-openai-historical',700,'OpenAI：完整的历史持股快照','2025年10月重组完成时 · 三项合计100%',b)

    b=box(130,127,566,94,['OpenAI Group PBC','商业主体'],fill='#E6F0E9')
    rows=[['OpenAI Foundation｜当前比例未确认','历史：26%，2025年10月'],['微软｜约24%','2026年9月30日；按转换后口径'],['软银／Vision Fund 2｜约13%','2026年10月1日完成投资后'],['现员工与前员工','各自当前合计比例未单独披露'],['其他投资人','各家当前比例未完整披露']]
    for i,ls in enumerate(rows):
        y=270+i*128; b+=box(160,y,536,94,ls)
        b+=path(f'M 160 {y+47} H 65 V 174 H 130')
    b+=text(24,972,'实线：持有经济股份；不同日期不拼成100%。',25,MUTED)
    b+=path('M 58 1025 H 130',True)+text(150,1035,'基金会独享全部董事任免权',29,G,600)
    b+=text(24,1113,'来源：OpenAI、微软季度报告、软银投资公告。',24,MUTED)
    svg('02-openai-current',1150,'OpenAI：目前能确认到哪一步','核对截至2026年11月6日 · 节点大小不表示持股比例',b)

    b=box(130,128,566,94,['Anthropic PBC','经济权益：完整比例未公开'],fill='#E6F0E9')
    rows=[['七位联合创始人','部分实益持股数已披露；比例留白'],['其他员工、前员工','合计经济持股比例未披露'],['机构投资人｜Amazon、Google等','各家完整经济比例未披露']]
    for i,ls in enumerate(rows):
        y=270+i*128; b+=box(160,y,536,94,ls)+path(f'M 160 {y+47} H 65 V 175 H 130')
    b+=text(24,711,'公益基金：全资子公司持有母公司股份',28,G,600)
    b+=box(24,746,672,94,['Anthropic PBC（同上方商业主体）','母公司'])
    b+=path('M 65 840 V 960')+path('M 655 960 V 840')
    b+=text(105,885,'母公司向下：全资持有基金主体',26,G)
    b+=text(105,929,'基金向上：持有母公司N股',26,G)
    b+=box(24,974,672,94,['Anthropic Public Benefit Fund','主体形式：LLC；不是LTBT信托'])
    b+=text(24,1125,'N股：846,840,960股',30,G,600)
    b+=text(24,1172,'对应2026年6月30日特定分母的5%。',26,MUTED)
    b+=text(24,1216,'该分母假设Amazon相关票据全部转换。',26,MUTED)
    b+=text(24,1271,'5%不是2026年11月的已确认经济比例。',26,G,600)
    b+=text(24,1330,'T／F／E主要承担治理功能，不混入经济饼图。',25,MUTED)
    b+=text(24,1385,'来源：Anthropic 2026年11月2日IPO修订文件。',24,MUTED)
    svg('03-anthropic-equity',1420,'Anthropic：持有人与经济权益','基准不同分别标注 · 未披露 ≠ 零持股',b)

    b=box(24,135,672,94,['一般股东表决事项','F股50.1%｜A股合计49.9%'],fill='#E6F0E9')
    b+=box(24,285,322,130,['LTBT长期利益信托','持有1股T股','全部T股的100%'])
    b+=box(374,285,322,130,['创始人实体＋A股','F股由七位联合','创始人实体持有'])
    b+=path('M 185 415 V 479')+path('M 535 415 V 479')
    b+=box(24,492,322,94,['选任4个T类席位','通常构成董事多数'])
    b+=box(374,492,322,94,['选任其余3席','A股与F股共同表决'])
    b+=text(24,655,'七个法定席位 ≠ 七人均已就任。',27,G,600)
    b+=text(24,704,'一个特定T类席位另有委员会／员工表决程序。',25,MUTED)
    b+=text(24,755,'50.1%是表决权，不是创始人经济持股。',27,G,600)
    b+=text(24,823,'来源：IPO申报文件及拟生效股东协议。',24,MUTED)
    svg('04-anthropic-governance',860,'Anthropic：拟上市决策权配置','拟于IPO前后实施 · 不作为全部已生效机制展示',b)

def inline(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',lambda m:f'<strong style="{THEME["strong"]}">{m[1]}</strong>',s)
    s=re.sub(r'\[(\d+)\]',lambda m:f'<sup style="font-size:11px;color:#557366;"><a href="#source-{m[1]}" style="color:#557366;text-decoration:none;">[{m[1]}]</a></sup>',s)
    return s

def make_body(embed=False):
    lines=(ROOT/'article-v1.md').read_text().splitlines(); out=[]; i=0
    out.append('<p style="font-size:13px;color:#557366;letter-spacing:2px;margin:22px 0 8px;">旁观机器 / MACHINE OBSERVER</p>')
    while i<len(lines):
        line=lines[i].strip()
        if not line: i+=1; continue
        if line.startswith('# '):
            out.append(f'<h1 style="{THEME["h1"]}">{inline(line[2:])}</h1>'); i+=1; continue
        if line.startswith('## '):
            out.append(f'<h2 style="{THEME["h2"]}">{inline(line[3:])}</h2>'); i+=1; continue
        if line.startswith('### '):
            out.append(f'<h3 style="{THEME["h3"]}">{inline(line[4:])}</h3>'); i+=1; continue
        if line.startswith('> '):
            out.append(f'<section style="{THEME["blockquote"]}"><p style="margin:0;line-height:1.75;color:#365B46;">{inline(line[2:])}</p></section>'); i+=1; continue
        im=re.fullmatch(r'!\[(.*?)\]\((.*?)\)',line)
        if im:
            alt,src=im.groups()
            if embed:
                data=(ROOT/src).read_bytes(); src='data:image/png;base64,'+base64.b64encode(data).decode()
            out.append(f'<section style="margin:26px 0;"><img src="{esc(src)}" alt="{esc(alt)}" style="display:block;width:100%;max-width:100%;height:auto;margin:0;"/><p style="font-size:13px;color:#61746A;text-align:left;line-height:1.65;margin:10px 0 0;">{inline(alt)}</p></section>'); i+=1; continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                rr=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?',c) for c in rr): rows.append(rr)
                i+=1
            tab='<table style="border-collapse:collapse;width:100%;table-layout:fixed;margin:24px 0;font-size:15px;letter-spacing:0;line-height:1.65;"><thead><tr>'
            for j,c in enumerate(rows[0]): tab+=f'<th scope="col" style="border:1px solid #C7DDCF;padding:10px 9px;background:#F2F7F3;color:#17633F;text-align:left;width:{40 if j==0 else 60}%;font-size:15px;word-break:break-word;">{inline(c)}</th>'
            tab+='</tr></thead><tbody>'
            for row in rows[1:]:
                tab+='<tr>'
                for j,c in enumerate(row):
                    numeric=bool(re.match(r'^\d[\d,]+股$',c))
                    tab+=f'<td style="border:1px solid #DFE7E1;padding:10px 9px;color:#333333;vertical-align:top;text-align:{"right" if numeric else "left"};word-break:break-word;font-size:15px;{("font-variant-numeric:tabular-nums;white-space:nowrap;" if numeric else "")}">{inline(c)}</td>'
                tab+='</tr>'
            out.append(tab+'</tbody></table>'); continue
        if line.startswith('*') and line.endswith('*'):
            out.append(f'<p style="font-size:14px;color:#61746A;line-height:1.7;margin:22px 0;">{inline(line[1:-1])}</p>'); i+=1; continue
        if line=='OpenAI与Anthropic的股权、控制权及公共利益治理实验':
            out.append(f'<p style="text-align:center;font-size:15px;color:#61746A;line-height:1.8;margin:0 0 28px;">{inline(line)}</p>'); i+=1; continue
        buf=[line]; i+=1
        while i<len(lines) and lines[i].strip(): buf.append(lines[i].strip()); i+=1
        out.append(f'<p style="{THEME["p"]}">{inline(" ".join(buf))}</p>')
    out.append(f'<hr style="{THEME["hr"]}"/><h2 style="{THEME["h2"]}">资料来源与核对口径</h2>')
    out.append('<p style="font-size:13px;line-height:1.7;color:#61746A;margin:16px 0;">来源编号对应正文。股权数据、历史阶段与拟上市安排以文中日期为准。图表为原创整理；未知比例保留空白，不按融资额推算。</p>')
    for s in SOURCES:
        out.append(f'<p id="source-{s["id"]}" style="font-size:13px;line-height:1.7;color:#61746A;margin:12px 0;word-break:break-word;">[{s["id"]}] <a href="{esc(s["url"])}" style="color:#17633F;text-decoration:none;border-bottom:1px solid #C7DDCF;">{esc(s["title"])}</a></p>')
    out.append('<p style="font-size:13px;color:#61746A;text-align:center;margin:34px 0 0;letter-spacing:2px;">旁观机器 · MACHINE OBSERVER</p>')
    return f'<section id="article" style="{THEME["container"]}box-sizing:border-box;padding-top:4px;padding-bottom:32px;">'+ '\n'.join(out)+'</section>'

def make_html():
    body=make_body(False); (ROOT/'article-v1-body.html').write_text(body)
    embedded=make_body(True)
    shell='''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>谁拥有AI公司，谁有权决定它的未来？｜旁观机器</title><style>html{background:#eef2ee}body{margin:0}nav{max-width:720px;margin:20px auto;padding:0 16px;font:13px/1.8 -apple-system,BlinkMacSystemFont,"PingFang SC",sans-serif;color:#557366}button,a.tool{display:inline-block;cursor:pointer;border:1px solid #c7ddcf;background:#fff;border-radius:4px;color:#17633f;padding:8px 12px;font:inherit;text-decoration:none;margin:5px 5px 5px 0}main{max-width:440px;margin:16px auto 40px;background:#fff;box-shadow:0 6px 24px #173e2910}img{cursor:zoom-in}dialog{border:0;padding:8px;max-width:96vw;max-height:95vh;background:#fff}dialog::backdrop{background:#16251fcc}dialog img{width:720px;max-width:90vw;height:auto}dialog button{display:block;margin-left:auto}@media(max-width:480px){html{background:#fff}main{margin:0 auto;box-shadow:none}nav{margin:10px auto;padding:0 12px}}</style></head><body><nav><span>旁观机器 · 排版审阅版 v1 · 标题候选 · 数据截至2026-11-06</span><br><button type="button" data-width="375">手机375px</button><button type="button" data-width="440">阅读440px</button><button type="button" data-width="720">宽屏720px</button><button type="button" id="copy">复制排版正文</button><a class="tool" href="images-v1.zip" download>下载4张配图</a><span id="copy-status" role="status"></span><br>本页图片已嵌入，可离线打开。复制到135后请用配图包逐张上传、核对替换；未实际验证135粘贴。引用可点击查阅。</nav><main>BODY</main><dialog id="zoom"><button id="close" type="button">关闭图片</button><img alt="图表放大"/></dialog><script>document.querySelectorAll('[data-width]').forEach(b=>b.onclick=()=>document.querySelector('main').style.maxWidth=b.dataset.width+'px');document.querySelectorAll('#article img').forEach(im=>im.onclick=()=>{document.querySelector('#zoom img').src=im.src;document.querySelector('#zoom img').alt=im.alt;document.querySelector('#zoom').showModal()});document.querySelector('#close').onclick=()=>document.querySelector('#zoom').close();document.querySelector('#copy').onclick=async()=>{const a=document.querySelector('#article');try{if(navigator.clipboard&&window.ClipboardItem){await navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([a.outerHTML],{type:'text/html'}),'text/plain':new Blob([a.innerText],{type:'text/plain'})})]);document.querySelector('#copy-status').textContent='已复制；图片请在135上传核对。'}else{const s=getSelection(),r=document.createRange();r.selectNodeContents(a);s.removeAllRanges();s.addRange(r);if(!document.execCommand('copy'))throw new Error();document.querySelector('#copy-status').textContent='已复制；图片请在135上传核对。'}}catch(e){const s=getSelection(),r=document.createRange();r.selectNodeContents(a);s.removeAllRanges();s.addRange(r);document.querySelector('#copy-status').textContent='正文已选中，请按⌘C复制。'}};</script></body></html>'''
    (ROOT/'article-v1.html').write_text(shell.replace('BODY',embedded))
    counts={'chinese_characters':len(re.findall(r'[\u4e00-\u9fff]',(ROOT/'article-v1.md').read_text())),'sources':len(SOURCES),'figures':4}
    (ROOT/'qa/content-stats.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2))
    print(json.dumps(counts,ensure_ascii=False))

if __name__=='__main__':
    import sys
    make_charts()
    if '--charts-only' not in sys.argv: make_html()
