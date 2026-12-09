const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:880,height:660}});
fs.mkdirSync('png',{recursive:true});
for(const f of fs.readdirSync('html')){await p.goto('file://'+process.cwd()+'/html/'+f);await p.waitForTimeout(300);
await p.screenshot({path:'png/'+f.replace('.html','.png'),omitBackground:true});}
await b.close();})();
