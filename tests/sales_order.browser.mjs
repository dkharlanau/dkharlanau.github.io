import assert from 'node:assert/strict';
import {mkdir, writeFile} from 'node:fs/promises';
import {resolve} from 'node:path';
import {launchBrowser, startStaticServer} from '../scripts/visual_smoke_test.mjs';

const [root='_site', out='reports/sales-order', mode='after']=process.argv.slice(2);
const before=mode==='before';
const hub='/labs/enterprise-context/', route=hub+'sales-order/', anchor='#dependency-engine';
await mkdir(out,{recursive:true});
const {server,baseUrl}=await startStaticServer(resolve(root));
const browser=await launchBrowser();
const rows=[],failures=[];
const verify=(ok,...args)=>{if(!ok)failures.push(args)};
async function settle(page){
  await page.evaluate(async()=>{
    await document.fonts.ready;
    await Promise.all([...document.images].filter(image=>{
      const r=image.getBoundingClientRect();
      return r.width&&r.height&&r.top<innerHeight&&r.bottom>0&&image.src.startsWith(location.origin+'/');
    }).map(image=>image.decode()));
  });
}
async function check(page,label,selector=anchor){
  await settle(page);
  if(label.includes('link'))await page.locator(selector).waitFor({state:'visible'});
  if(label.includes('link'))await page.waitForFunction(sel=>document.querySelector(sel)?.getBoundingClientRect().top<innerHeight,selector,{polling:50,timeout:2500}).catch(()=>{});
  const data=await page.locator(selector).evaluate(el=>{
    const header=document.querySelector('.site-header').getBoundingClientRect();
    const box=el.getBoundingClientRect();
    const broken=[];
    for(const e of el.querySelectorAll('.dk-order, .dk-order *')){
      const r=e.getBoundingClientRect();
      if(!r.width||!r.height||getComputedStyle(e).clipPath==="inset(50%)"||e.closest('details:not([open]) :not(summary)'))continue;
      if(r.left<box.left-2||r.right>box.right+2||e.scrollWidth>e.clientWidth+2&&e.clientWidth)
        broken.push([e.tagName,e.className,e.textContent.slice(0,42)]);
    }
    for(const group of el.querySelectorAll('.dk-route ol,.dk-comparison,.dk-evaluation ol,fieldset')){
      const items=[...group.children].map(x=>x.getBoundingClientRect()).filter(r=>r.width);
      for(const [i,a] of items.entries())for(const b of items.slice(i+1)){
        if(Math.min(a.bottom,b.bottom)>Math.max(a.top,b.top)+1&&Math.min(a.right,b.right)>Math.max(a.left,b.left)+1)broken.push('overlap');
      }
    }
    const stages=[...el.querySelectorAll('.dk-route li')];
    for(const stage of stages.slice(1)){
      const line=getComputedStyle(stage,'::before'), r=stage.getBoundingClientRect();
      const left=r.left+parseFloat(line.left), top=r.top+parseFloat(line.top);
      for(const target of el.querySelectorAll('.dk-route li svg, .dk-route li>span')){
        const b=target.getBoundingClientRect();
        if(Math.min(top+parseFloat(line.height),b.bottom)>Math.max(top,b.top)&&Math.min(left+parseFloat(line.width),b.right)>Math.max(left,b.left))broken.push({stage:stage.innerText,target:target.tagName,left,top,width:line.width,height:line.height});
      }
    }
    return {width:innerWidth,overflow:document.documentElement.scrollWidth-innerWidth,top:box.top,
      header:header.bottom,background:getComputedStyle(document.body).backgroundColor,broken};
  });
  rows.push({label,...data});
  verify(!data.broken.length&&data.overflow<=1,label,data);
  if(label.includes('link'))verify(data.top>=data.header-1&&data.top<300,label,'target clearance',data);
}
async function inspect(width,js,scheme){
  const tag=`${mode}-${width}-${js?'js':'static'}-${scheme}`;
  console.log(tag);
  const page=await browser.newPage({viewport:{width,height:920},javaScriptEnabled:js,colorScheme:scheme,reducedMotion:'reduce'});
  await page.route('**/*',r=>r.request().url().startsWith(baseUrl+'/')?r.continue():r.abort());
  page.on('pageerror',e=>failures.push([tag,e.message]));
  page.setDefaultTimeout(6000);
  const snap=async(key,loc=page)=>loc.screenshot({path:resolve(out,tag+'-'+key+'.png'),animations:'disabled'});
  await page.goto(baseUrl+hub);
  await page.locator('a[href="'+route+'"]').first().click();
  await page.waitForURL(baseUrl+route);
  await settle(page);
  if(js&&scheme==='light')await snap('entry');
  if(!before){
    const links=await page.locator('.ecg-decision-columns > div > p > a:only-child').evaluateAll(items=>
      items.map(a=>{
        const box=a.getBoundingClientRect(), previous=a.parentElement.previousElementSibling?.getBoundingClientRect();
        return {path:a.pathname, size:parseFloat(getComputedStyle(a).fontSize),
          inFlow:box.left>=0&&box.right<=innerWidth+1&&(!previous||box.top>=previous.bottom-1)};
      }));
    for(const key of ['pricing','credit','billing']){
      const link=links.find(item=>item.path===hub+key+'/');
      verify(link&&link.size>=14&&link.inFlow,tag,'visible decision destination',key,link);
    }
    await page.locator('a[href="'+anchor+'"]').first().click();
    await page.waitForURL(baseUrl+route+anchor);
    await check(page,tag+'-link-click');
  }
  await page.goto('about:blank');
  await page.goto(baseUrl+route+anchor);
  await check(page,tag+'-link-direct');
  const section=page.locator(anchor);
  await snap('target');
  await snap('section',section);
  if(!before){
    const item=section.locator('.dk-order');
    const source=item.locator('.dk-provenance');
    const radios=item.getByRole('radio');
    verify((await item.locator('.dk-balance').innerText()).replace(/\s+/g,' ').includes('60 of 100 at Plant B'),tag,'default');
    verify(await item.locator('[data-state=found]').count()===1&&await item.locator('[data-state=skipped]').count()===2,tag,'priority');
    await radios.first().focus();
    await page.keyboard.press('ArrowRight');
    verify(await radios.last().isChecked()&&await radios.last().evaluate(el=>el.matches(':focus-visible')),tag,'keyboard');
    const text=await item.innerText();
    verify(text.includes('Re-evaluation required')&&text.includes('Recheck')&&!/60|Found|40 units|Plant B is proposed/.test(text),tag,'unsupported result');
    verify(await item.locator('.dk-direct').evaluate(el=>getComputedStyle(el).borderTopStyle)==='dashed',tag,'hypothetical path');
    await check(page,tag+'-explicit');
    await snap('explicit',section);
    await page.keyboard.press('ArrowLeft');
    await page.keyboard.press('Tab');
    await page.keyboard.press('Enter');
    verify(await item.locator('details[open]').count()===1&&await item.locator('.dk-units').isVisible(),tag,'restore and explain');
    await page.keyboard.press('Tab');
    await page.keyboard.press('Space');
    verify((await item.innerText()).includes('ATP confirmed 60 of 100'),tag,'explanation');
    await page.keyboard.press('Tab');
    await page.keyboard.press('Enter');
    verify(await source.isVisible()&&await source.locator('ol li').first().isVisible()&&await source.locator('ul:first-of-type li').count()===13&&await source.locator('ol li').count()===8,tag,'sources');
    await check(page,tag+'-expanded');
    if(js&&scheme==='light')await snap('sources',source);
    await source.locator('a[href^="#order-source-"]').first().click();
    await check(page,tag+'-link-source',':target');
    for(const resized of [320,768,1440,390]){
      await page.setViewportSize({width:resized,height:900});
      await check(page,tag+'-resize-'+resized);
    }
    if(scheme==='light'){
      await item.locator('label').last().click();
      verify(await radios.last().isChecked(),tag,'pointer selection');
      await page.emulateMedia({media:'print'});
      const printed=await item.locator('.dk-route').innerText();
      verify(printed.includes('Plant B')&&printed.includes('60 units')&&!printed.includes('Recheck'),tag,'print');
      await page.emulateMedia({media:'screen'});
    }
  }
  if(js&&scheme==='light'){
    await page.setViewportSize({width,height:920});
    for(const [name,path] of Object.entries({home:'/',cv:'/cv/',knowledge:'/knowledge/',atp:hub+'atp/',pricing:hub+'pricing/'})){
      assert.equal((await page.goto(baseUrl+path)).status(),200);
      await settle(page);
      await check(page,tag+'-'+name,'body');
      await snap(name);
    }
  }
  await page.close();
}
try{
  for(const [js,scheme] of [[true,'light'],[false,'light'],[true,'dark']]){
    await Promise.all([1440,390,320].map(w=>inspect(w,js,scheme)));
  }
} finally {
  await writeFile(resolve(out,mode+'.json'),JSON.stringify({browser:browser.version(),rows,failures},null,2));
  await browser.close();server.close();
}
console.log(mode,rows.length,'observations',failures.length,'failures');
assert.deepEqual(failures,[]);
