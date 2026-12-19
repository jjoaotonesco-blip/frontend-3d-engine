/* Offline static deck + optional real GLB, controlled only by slide advance. */
(()=>{
 const slides=[...document.querySelectorAll(".slide")];
 let current=0;let viewers=[];
 function resize(){
  const s=Math.min(innerWidth/1920,innerHeight/1080);
  document.getElementById("deck").style.transform="scale("+s+")";
  for(const viewer of viewers)viewer.resize();
 }
 function show(i){
  if(i<0||i>=slides.length)return;
  slides[current].classList.remove("current");
  current=i;slides[i].classList.add("current");
  if(window.gsap && !matchMedia("(prefers-reduced-motion: reduce)").matches){
   const main=slides[i].querySelector(".content");
   if(main) window.gsap.fromTo(main,{autoAlpha:0,y:18},{autoAlpha:1,y:0,duration:.38,ease:"power2.out"});
  }
  document.getElementById("counter").textContent=String(i+1).padStart(2,"0")+" / "+String(slides.length).padStart(2,"0");
  for(const viewer of viewers)viewer.renderIfVisible();
 }
 document.getElementById("prev").onclick=()=>show(current-1);
 document.getElementById("next").onclick=()=>show(current+1);
 window.addEventListener("keydown",e=>{
  if(["ArrowRight","PageDown"," "].includes(e.key)){e.preventDefault();show(current+1)}
  if(["ArrowLeft","PageUp"].includes(e.key)){e.preventDefault();show(current-1)}
 });
 window.addEventListener("resize",resize);resize();
 (async()=>{
  if(!window.WebGLRenderingContext)return;
  try{
   const THREE=await import("./three/three.module.js");
   const {GLTFLoader}=await import("./three/GLTFLoader.js");
   for(const stage of document.querySelectorAll("[data-3d-stage]")){
    const renderer=new THREE.WebGLRenderer({antialias:true,alpha:true});
    renderer.setPixelRatio(1.5);renderer.setClearColor(0,0);
    renderer.outputColorSpace=THREE.SRGBColorSpace;
    renderer.toneMapping=THREE.ACESFilmicToneMapping;
    const scene=new THREE.Scene();
    scene.add(new THREE.HemisphereLight(0xfff1dc,0x61706a,2.1));
    const key=new THREE.DirectionalLight(0xffffff,3.8);key.position.set(-7,12,8);scene.add(key);
    const fill=new THREE.DirectionalLight(0xb7d4ee,1.8);fill.position.set(6,4,-8);scene.add(fill);
    const camera=new THREE.PerspectiveCamera(36,1,.1,150);
    let loaded=false;
    const viewer={
      resize(){renderer.setSize(stage.clientWidth,stage.clientHeight,false);camera.aspect=stage.clientWidth/stage.clientHeight;camera.updateProjectionMatrix();this.renderIfVisible()},
      renderIfVisible(){if(loaded&&stage.closest(".slide").classList.contains("current"))renderer.render(scene,camera)}
    };
    stage.insertBefore(renderer.domElement,stage.firstChild);
    renderer.domElement.style.display="none";viewers.push(viewer);
    new GLTFLoader().load("./assets/truck.glb",asset=>{
      const obj=asset.scene;scene.add(obj);
      const bounds=new THREE.Box3().setFromObject(obj);
      const center=bounds.getCenter(new THREE.Vector3());
      const size=bounds.getSize(new THREE.Vector3());
      const distance=Math.max(size.x,size.y,size.z)*1.5;
      camera.position.copy(center).add(new THREE.Vector3(distance*.85,distance*.53,distance));
      camera.lookAt(center);camera.near=.1;camera.far=distance*12;camera.updateProjectionMatrix();
      loaded=true;renderer.domElement.style.display="block";stage.querySelector(".fallback-truck").style.display="none";
      viewer.resize();
    },undefined,()=>{renderer.dispose();renderer.domElement.remove()});
    viewer.resize();
   }
  }catch(e){console.warn("Static fallback: 3D modules unavailable",e.message)}
 })();
})();
