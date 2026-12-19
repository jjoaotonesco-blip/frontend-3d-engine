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
 await page.waitForTimeout(900);
 await page.screenshot({path:output+"/slide01-desktop.png"});
 const nextSlide=async(number)=>{
   // The WebGL software renderer can delay a GSAP transition by seconds in CI.
   // A click during the busy animation is intentionally ignored by the UI.
   // Retry the real user click, then assert the requested slide number.
   let reached=false;
   for(let attempt=0;attempt<3;attempt++){
     await page.locator("#next").click({timeout:20000});
     try{
       await page.waitForFunction(n=>document.querySelector("#counter")?.textContent?.trim()?.startsWith(String(n).padStart(2,"0")),number,{timeout:12000});
       reached=true;break;
     }catch(e){
       if(attempt===2)throw new Error("Slide "+number+" did not open after three user clicks; current: "+await page.locator("#counter").innerText(),{cause:e});
       await page.waitForTimeout(900);
     }
   }
   assert.ok(reached);
   await page.waitForTimeout(1800);
 };
 const prevText=await page.locator("h1").innerText();
 await nextSlide(2);
 assert.notEqual(await page.locator("h1").innerText(),prevText);
 assert.ok(await page.locator(".hotspot").count()>0,"inspection hotspots missing");
 await page.locator(".hotspot").first().click();
 assert.ok((await page.locator("#detail-title").innerText()).length>4,"hotspot did not open detail");
 await page.screenshot({path:output+"/slide02-hotspot.png"});
 await page.locator("#detail-close").click();
 await nextSlide(3);
 await page.screenshot({path:output+"/slide03-trailer.png"});
 await nextSlide(4);
 await page.screenshot({path:output+"/slide04-load.png"});
 await nextSlide(5);
 await page.screenshot({path:output+"/slide05-forklift.png"});
 await nextSlide(6);
 await page.screenshot({path:output+"/slide06-forklift.png"});
 await nextSlide(7);
 await nextSlide(8);
 assert.equal(await page.locator("#check-panel.active").count(),1,"final checklist not visible");
 assert.equal(await page.locator("#checks label").count(),5);
 for(const box of await page.locator("#checks input").all())await box.check();
 assert.ok((await page.locator("#check-result").innerText()).includes("5 / 5"),"checklist not interactive");
 await page.screenshot({path:output+"/slide08-checklist.png"});
 await page.setViewportSize({width:390,height:844});
 await page.screenshot({path:output+"/slide08-mobile.png",fullPage:true});
 assert.ok(await page.locator("#next").isDisabled());
 assert.ok(errors.length===0,"Browser JavaScript/WebGL errors: "+errors.join(" | "));
 const report={result:"pass",screenshots:8,webglLoaded:true,slideCount:8,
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
