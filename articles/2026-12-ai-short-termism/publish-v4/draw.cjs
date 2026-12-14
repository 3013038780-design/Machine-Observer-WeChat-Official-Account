const {chromium}=require('playwright-core');
(async()=>{let b=await chromium.launch({channel:'chrome'});try{let p=await b.newPage({viewport:{width:360,height:800},deviceScaleFactor:4});await p.goto(require('url').pathToFileURL(process.cwd()+'/skills.html').href);await p.locator('main').screenshot({path:'skills.png'});}finally{await b.close()}})()
