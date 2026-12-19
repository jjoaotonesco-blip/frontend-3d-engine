/* Browser-based QA, not a syntax-only test.
 * Requires playwright package and Playwright Chromium installed in CI.
 * Run from repo root AFTER the Broadside build has produced dist/broadside.
 */
import assert from "node:assert/strict";
import fs from "node:fs";
import {spawn} from "node:child_process";
import {chromium} from "playwright";

const output="output/browser-qa";
fs.mkdirSync(output,{recursive:true});
const server=spawn("python3",["-m","http.server","8765","--bind","127.0.0.1","--directory","dist/broadside"],{stdio:"pipe"});
let browser;
const delay=ms=>new Promise(r=>setTimeout(r,ms));
try{
 await delay(1200);
 browser=await chromium.launch({headless:true,args:[
  "--no-sandbox","--disable-dev-shm-usage","--use-gl=angle",
  "--use-angle=swiftshader","--enable-unsafe-swiftshader"
 ]});
 const page=await browser.newPage({viewport:{width:1440,height:900},deviceScaleFactor:1});
 const errors=[];
 page.on("pageerror",e=>errors.push(String(e)));
 page.on("console",m=>{if(m.type()==="error")errors.push(m.text())});
 const response=await page.goto("http://127.0.0.1:8765/index.html",{waitUntil:"domcontentloaded",timeout:30000});
 assert.equal(response.status(),200);
 try{
  await page.waitForFunction(()=>document.querySelector("#load-status")?.textContent?.includes("OPERACIONAL"),null,{timeout:45000});
 }catch(e){
  await page.screenshot({path:output+"/diagnostic-first-page.png"});
  const debug=await page.evaluate(()=>({
   loadStatus:document.querySelector("#load-status")?.textContent,
   canvas:document.querySelector("canvas")?.getBoundingClientRect()?.toJSON(),
   ready:document.querySelector(".render-ready")!==null,
   scripts:[...document.scripts].map(x=>x.src).filter(Boolean),
   resources:performance.getEntriesByType("resource").map(x=>({name:x.name,duration:x.duration,transferSize:x.transferSize})).filter(x=>/glb|js/.test(x.name))
  }));
  fs.writeFileSync(output+"/diagnostic.json",JSON.stringify({debug,errors},null,2));
  throw e;
 }
 assert.equal(await page.locator(".render-ready").count(),1,"3D model did not render");
 await page.screenshot({path:output+"/slide01-desktop.png"});
 const prevText=await page.locator("h1").innerText();
 await page.locator("#next").click();await page.waitForTimeout(1400);
 assert.notEqual(await page.locator("h1").innerText(),prevText);
 assert.ok(await page.locator(".hotspot").count()>0,"inspection hotspots missing");
 await page.locator(".hotspot").first().click();
 assert.ok((await page.locator("#detail-title").innerText()).length>4,"hotspot did not open detail");
 await page.screenshot({path:output+"/slide02-hotspot.png"});
 await page.locator("#detail-close").click();
 for(let i=0;i<2;i++){await page.locator("#next").click();await page.waitForTimeout(1100)}
 await page.screenshot({path:output+"/slide04-load.png"});
 for(let i=0;i<2;i++){await page.locator("#next").click();await page.waitForTimeout(1100)}
 await page.screenshot({path:output+"/slide06-forklift.png"});
 for(let i=0;i<2;i++){await page.locator("#next").click();await page.waitForTimeout(1100)}
 assert.equal(await page.locator("#check-panel.active").count(),1,"final checklist not visible");
 assert.equal(await page.locator("#checks label").count(),5);
 for(const box of await page.locator("#checks input").all())await box.check();
 assert.ok((await page.locator("#check-result").innerText()).includes("5 / 5"),"checklist not interactive");
 await page.screenshot({path:output+"/slide08-checklist.png"});
 await page.setViewportSize({width:390,height:844});
 await page.screenshot({path:output+"/slide08-mobile.png",fullPage:true});
 assert.ok(await page.locator("#next").isDisabled());
 assert.ok(errors.length===0,"Browser JavaScript/WebGL errors: "+errors.join(" | "));
 const report={result:"pass",screenshots:6,webglLoaded:true,slideCount:8,
  responsiveView:"390x844",hotspots:true,checklist:true};
 fs.writeFileSync(output+"/result.json",JSON.stringify(report,null,2));
 console.log("BROWSER_QA_PASS",JSON.stringify(report));
}catch(e){
 fs.writeFileSync(output+"/failure.txt",String(e)+"\n"+(e?.stack||""));
 console.error("BROWSER_QA_FAIL",e);
 process.exitCode=1;
}finally{
 if(browser)await browser.close();
 server.kill("SIGTERM");
}
