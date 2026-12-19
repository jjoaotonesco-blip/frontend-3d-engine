import fs from "node:fs";
import path from "node:path";
const out=path.resolve("dist");
fs.mkdirSync(path.join(out,"three"),{recursive:true});
fs.mkdirSync(path.join(out,"assets"),{recursive:true});
for(const f of ["index.html","style.css","app.js"])fs.copyFileSync(path.join("web",f),path.join(out,f));
const base="node_modules/three";
const files={
 "three.module.js":"build/three.module.js",
 "GLTFLoader.js":"examples/jsm/loaders/GLTFLoader.js",
 "../utils/BufferGeometryUtils.js":"examples/jsm/utils/BufferGeometryUtils.js",
 "../utils/SkeletonUtils.js":"examples/jsm/utils/SkeletonUtils.js"
};
for(const [to,from] of Object.entries(files)){
 const target=path.resolve(out,"three",to);
 fs.mkdirSync(path.dirname(target),{recursive:true});
 fs.copyFileSync(path.join(base,from),target);
}
fs.copyFileSync(path.join("node_modules","gsap","dist","gsap.min.js"),path.join(out,"gsap.min.js"));
const asset="output/truck/truck.glb";
if(fs.existsSync(asset))fs.copyFileSync(asset,path.join(out,"assets/truck.glb"));
console.log("HTML files created in dist/; no network required at runtime.");
