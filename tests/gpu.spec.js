import {test,expect} from '@playwright/test';
import fs from 'node:fs';
test('GPU render readback on desktop and mobile',async({browser})=>{
 fs.mkdirSync('screenshots',{recursive:true});
 for(const viewport of [{width:1600,height:900},{width:873,height:393}]){
 const page=await browser.newPage({viewport,recordVideo:{dir:'screenshots/video',size:viewport}});
 await page.goto('/');
 const result=await page.evaluate(()=>{
 const c=document.createElement('canvas');c.width=c.height=64;
 const gl=c.getContext('webgl2',{preserveDrawingBuffer:true});if(!gl)return {ok:false};
 gl.clearColor(0.25,0.5,0.75,1);gl.clear(gl.COLOR_BUFFER_BIT);
 const p=new Uint8Array(4);gl.readPixels(32,32,1,1,gl.RGBA,gl.UNSIGNED_BYTE,p);
 return {ok:Math.abs(p[0]-64)<2&&Math.abs(p[1]-128)<2&&Math.abs(p[2]-191)<2, pixel:[...p],renderer:gl.getParameter(gl.RENDERER)};
 });
 expect(result.ok,JSON.stringify(result)).toBe(true);
 fs.writeFileSync('screenshots/gpu-'+viewport.width+'.json',JSON.stringify(result,null,2));
 await expect(page.locator('html')).toHaveAttribute('data-truck','loaded',{timeout:30000});
 await page.screenshot({path:'screenshots/gpu-'+viewport.width+'.png'});
 await page.close();
 }
});
