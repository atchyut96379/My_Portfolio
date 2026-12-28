// Run with Node, Playwright and Chrome. No hosting or external requests required.
const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs');
const {pathToFileURL} = require('node:url');
const folder = path.resolve(process.argv[2] || 'dist');
const output = path.resolve('review/screenshots');
fs.mkdirSync(output,{recursive:true});

async function main(){
  const browser = await chromium.launch({channel:'chrome'});
  const errors = [];
  try {
    for(const [width,height] of [[1440,900],[390,844],[320,568],[360,800],[430,932],[667,320],[768,1024],[860,640],[1024,768],[1280,720]]){
      const page = await browser.newPage({viewport:{width,height},isMobile:width<=850,hasTouch:width<=850,reducedMotion:'reduce'});
      page.on('pageerror',e=>errors.push(e.message));
      page.on('requestfailed',r=>errors.push(r.url()));
      page.setDefaultTimeout(3500);
      await page.goto(pathToFileURL(path.join(folder,'index.html')).href);
      await page.evaluate(()=>document.fonts.ready);
      const check = async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'Overflow '+width);
      await check();
      assert.equal(await page.locator('.gallery-open, img[src*="images/projects/"]').count(),0);
      assert.equal(await page.locator('main > section').count(),7);
      assert(await page.evaluate(()=>document.querySelector('.art').naturalWidth>0));
      for (const href of await page.locator('a').evaluateAll(as=>as.map(a=>a.getAttribute('href')))) {
        if(href.startsWith('#')) assert.equal(await page.locator(href).count(),1,href);
        else if(!href.includes(':')) assert(fs.existsSync(path.join(folder,href)),href);
      }
      const snap = name=>page.screenshot({path:path.join(output,'V3-'+name+'.png')});
      {
        if(width===1440||width===390) await snap(width);
        await page.click('#theme-toggle');
        await page.reload();
        assert.equal(await page.locator('html').getAttribute('data-theme'),'light');
        await check();
        if(width===1440||width===390) await snap(width+'-light');
        await page.click('#theme-toggle');
      }
      if(width<=850){
        await page.click('#menu-btn');
        assert(await page.locator('header a[href="#contact"]:visible').count());
        assert(await page.locator('nav').evaluate(n=>n.getBoundingClientRect().bottom<=innerHeight+1));
        await page.keyboard.press('Escape');
        assert.equal(await page.locator('#menu-btn').getAttribute('aria-expanded'),'false');
        await page.click('#menu-btn');
      }
      await page.click('nav a[href="#projects"]');
      await page.click('.flow button:nth-child(4)');
      assert.match(await page.innerText('#stage'),/duplicate/);
      await page.click('#lakehouse summary');
      await page.locator('details').evaluateAll(items=>items.forEach(item=>item.open=true));
      await check();
      if(width===1440){
        await page.evaluate(()=>document.querySelector('#projects').scrollIntoView());
        await snap('projects');
      }
      await page.selectOption('#file',{index:1});
      assert.match(await page.innerText('#result'),/ORDERS_FILE_NOT_FOUND/);
      await check();
      await page.click('#copy-email');
      await page.waitForSelector('#copy-status:not(:empty)');
      await page.close();
      console.log('Passed',width);
    }
    assert.deepEqual(errors,[]);
  } finally {await browser.close();}
}
main().catch(error=>{console.error(error);process.exitCode=1});
