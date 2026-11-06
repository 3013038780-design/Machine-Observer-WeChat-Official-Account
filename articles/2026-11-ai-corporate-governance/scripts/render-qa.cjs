const fs = require('fs');
const path = require('path');
const { spawnSync } = require('child_process');
const { chromium } = require('/Users/olivialee/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const root = path.resolve(__dirname, '..');
const python = '/Users/olivialee/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3';
const runBuild = args => {const r=spawnSync(python,[path.join(__dirname,'build.py'),...args],{encoding:'utf8'}); if(r.status!==0)throw new Error(r.stderr);if(r.stdout.trim())process.stdout.write(r.stdout)};
(async()=>{
  runBuild(['--charts-only']);
  const browser=await chromium.launch({headless:true});
  const page=await browser.newPage({viewport:{width:720,height:1400},deviceScaleFactor:2});
  const names=['01-openai-historical','02-openai-current','03-anthropic-equity','04-anthropic-governance'];
  for(const name of names){
    await page.goto('file://'+path.join(root,'assets/charts',name+'.svg'));
    await page.evaluate(()=>document.fonts.ready);
    await page.locator('svg').screenshot({path:path.join(root,'assets/charts',name+'.png')});
  }
  await page.close();
  runBuild([]);
  const results=[];
  for(const width of [375,390,720]){
    const p=await browser.newPage({viewport:{width,height:1080},deviceScaleFactor:1});
    const errors=[];p.on('pageerror',e=>errors.push(e.message));
    await p.goto('file://'+path.join(root,'article-v1.html'));
    await p.evaluate(()=>document.fonts.ready);
    await p.locator(`[data-width="${width===720?720:375}"]`).click();
    await p.evaluate(()=>window.scrollTo(0,0));
    const audit=await p.evaluate(()=>{
      const a=document.querySelector('#article');
      const tables=[...a.querySelectorAll('table')].map(t=>({width:t.getBoundingClientRect().width,scroll:t.scrollWidth,client:t.clientWidth}));
      const bad=[...a.querySelectorAll('p,h1,h2,h3,table,img')].filter(e=>{const r=e.getBoundingClientRect(),ar=a.getBoundingClientRect();return r.left<ar.left-1||r.right>ar.right+1}).map(e=>e.tagName+':'+e.textContent.slice(0,35));
      return {width:innerWidth,documentWidth:document.documentElement.scrollWidth,articleWidth:a.getBoundingClientRect().width,images:[...a.querySelectorAll('img')].map(im=>({ok:im.complete&&im.naturalWidth>0,width:im.naturalWidth})),tables,bad,headings:a.querySelectorAll('h2').length,inlineOnly:!a.querySelector('style,script,svg,iframe,canvas'),bodyFont:getComputedStyle(a).fontSize,lineHeight:getComputedStyle(a).lineHeight};
    });
    if(audit.documentWidth>width||audit.bad.length||audit.images.some(im=>!im.ok)||errors.length)throw new Error(JSON.stringify({audit,errors}));
    await p.screenshot({path:path.join(root,'qa',`mobile-${width}-opening.png`)});
    if(width===375){
      for(const [name,selector] of [['openai-table','table'],['founder-table','table:nth-of-type(2)']]){
        const el=p.locator(selector).first();await el.scrollIntoViewIfNeeded();
        await el.screenshot({path:path.join(root,'qa',name+'.png')});
      }
      const firstImage=p.locator('#article img').first();await firstImage.click();
      if(!await p.locator('dialog').evaluate(e=>e.open))throw new Error('image zoom failed');
      await p.locator('#close').click();
      await p.locator('#copy').click();
      audit.copyStatus=await p.locator('#copy-status').innerText();
      await p.evaluate(()=>getSelection().removeAllRanges());
      await p.locator('#article h2').last().scrollIntoViewIfNeeded();
      await p.screenshot({path:path.join(root,'qa','mobile-375-sources.png')});
      await p.locator('#article img').nth(1).scrollIntoViewIfNeeded();
      await p.screenshot({path:path.join(root,'qa','mobile-375-chart.png')});
    }
    results.push({...audit,errors});await p.close();
  }
  await browser.close();
  fs.writeFileSync(path.join(root,'qa','browser-audit.json'),JSON.stringify(results,null,2));
  console.log(JSON.stringify(results.map(x=>({viewport:x.width,overflow:x.bad.length,images:x.images.length,inlineOnly:x.inlineOnly,bodyFont:x.bodyFont,copyStatus:x.copyStatus})),null,2));
})().catch(e=>{console.error(e);process.exit(1)});
