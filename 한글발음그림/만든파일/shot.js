const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:1000},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/cards.html');await p.evaluate(()=>document.fonts.ready);const o=__dirname+'/../';const n=['1_ㄴ','2_ㅁ','3_ㅏ','4_ㅜ'];
const s=await p.$$('section');for(let i=0;i<4;i++)await s[i].screenshot({path:o+n[i]+'.png'});await p.pdf({path:o+'한글발음그림_네장.pdf',width:'1600px',height:'1000px',printBackground:true});await b.close()})()
