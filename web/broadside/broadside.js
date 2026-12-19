/* SST Broadside. Original editorial content; native GLB camera rather than orbit controls.
 * Blender GLBs are illustrative teaching props and do not certify legal/technical compliance.
 */
import * as THREE from "three";
import { GLTFLoader } from "three/addons/GLTFLoader.js";

const scenes=[
 {theme:"ink",name:"ABERTURA",label:"SEGURANÇA RODOVIÁRIA",
  title:"segurança<br>em movimento.",lead:"Cada viagem começa antes de ligar o motor. A prevenção está nas decisões que tomamos.",
  context:"01 — A CULTURA DE PREVENÇÃO",meta:"VEÍCULOS · CARGA · PESSOAS",object:"truck",
  caption:"CAMIÃO / VISTA TRÊS QUARTOS",camera:[-9,5.4,11],target:[0,1.0,0],zoom:1,
  hotspots:[]},
 {theme:"fire",name:"ANTES DA PARTIDA",label:"O VEÍCULO",
  title:"antes<br>de sair.",lead:"Um minuto de inspeção pode evitar uma situação crítica. Identifica anomalias e comunica-as antes de circular.",
  context:"02 — PREPARAÇÃO",meta:"PNEUS · LUZES · ACOPLAMENTO",object:"truck",
  caption:"VEÍCULO / INSPEÇÃO ORIENTADA",camera:[-8,3.8,9],target:[-.7,1.0,0],zoom:1.04,
  hotspots:[
   {x:62,y:69,title:"Pneus e rodas",body:"Observa o estado geral, danos visíveis e sinais de pressão anormal. A verificação técnica segue o procedimento do operador."},
   {x:48,y:44,title:"Iluminação",body:"Confirma que as luzes e os sinalizadores funcionam. Resolve as anomalias antes da circulação."},
   {x:79,y:59,title:"Acoplamento e documentação",body:"Confirma engates, ligações visíveis, documentação necessária e eventuais avisos do veículo."}]},
 {theme:"ink",name:"COMPARTIMENTO",label:"O SEMIRREBOQUE POR DENTRO",
  title:"por dentro<br>do risco.",lead:"Olhar apenas para o exterior não basta. A distribuição da mercadoria e os pontos de fixação começam no interior do semirreboque.",
  context:"03 — INSPEÇÃO DO COMPARTIMENTO",meta:"ESTRUTURA · FIXAÇÃO · PORTAS",object:"trailer",
  caption:"SEMIRREBOQUE / CORTE E PORTAS ARTICULADAS",camera:[8.7,4.7,9.3],target:[0,1.28,0],zoom:1.0,
  animate:true,
  hotspots:[
   {x:54,y:50,title:"Calhas de fixação",body:"Identifica pontos e calhas próprios para reter a carga. A seleção do sistema e a capacidade admissível dependem do equipamento e do plano de amarração."},
   {x:69,y:73,title:"Piso e apoios",body:"Procura danos, obstáculos e materiais soltos. Confirma que a carga terá apoio e distribuição adequados."},
   {x:80,y:38,title:"Portas e fechos",body:"Antes da abertura, avalia se a mercadoria pode estar apoiada nas portas. Mantém uma posição segura perante cargas potencialmente deslocadas."}]},
 {theme:"fire",name:"AMARRAÇÃO",label:"CINTAS E PONTOS DE ANCORAGEM",
  title:"fixar<br>é pensar.",lead:"A amarração tem de ser planeada, inspecionada e executada com o equipamento adequado. Não basta passar uma cinta por cima.",
  context:"04 — SEGURANÇA DA CARGA",meta:"CINTA · CATRACA · ANCORAGEM",object:"load",
  caption:"AMARRAÇÃO / DEMONSTRAÇÃO ANIMADA",camera:[3.5,4.2,6.1],target:[0,1.0,0],zoom:1.15,
  animate:true,
  hotspots:[
   {x:70,y:44,title:"Cinta têxtil",body:"Verifica identificação, desgaste, cortes e compatibilidade com o método de fixação definido."},
   {x:48,y:65,title:"Catraca",body:"Inspeciona o mecanismo e mantém mãos e corpo afastados de zonas de esmagamento durante a operação."},
   {x:79,y:82,title:"Ponto de ancoragem",body:"Utiliza pontos próprios, em bom estado e compatíveis com o plano de amarração. Não infiras a capacidade pela aparência."}]},
 {theme:"ink",name:"CARGA E DESCARGA",label:"EMPILHADOR",
  title:"na doca,<br>atenção.",lead:"A interação entre máquinas, mercadorias e pessoas exige percursos definidos, comunicação e visibilidade.",
  context:"05 — OPERAÇÕES DE CARGA",meta:"PERCURSOS · VISIBILIDADE · EQUIPAMENTO",object:"forklift",
  caption:"EMPILHADOR / ELEVAÇÃO ANIMADA",camera:[6.6,4.0,8.0],target:[0,1.3,0],zoom:1,
  animate:true,
  hotspots:[
   {x:66,y:75,title:"Garfos e carga",body:"Não permaneças junto de cargas elevadas ou entre garfos e estruturas. O manuseamento cabe ao operador autorizado."},
   {x:65,y:30,title:"Proteção superior",body:"A estrutura de proteção não substitui procedimentos de operação, visibilidade e utilização correta do equipamento."},
   {x:47,y:55,title:"Posto de condução",body:"Antes da manobra, confirma o percurso, a comunicação e as condições de operação."}]},
 {theme:"fire",name:"PESSOAS E MÁQUINAS",label:"CIRCULAÇÃO NA DOCA",
  title:"separar<br>salva.",lead:"Separa circulação pedonal e veículos sempre que possível. Nas interseções, reduz a exposição e confirma contacto visual.",
  context:"06 — SEGREGAÇÃO DE TRAJETOS",meta:"PEÕES · SINAIS · ZONAS DE MANOBRA",object:"forklift",
  caption:"EMPILHADOR / ZONAS DE ATENÇÃO",camera:[-5,3.8,8.1],target:[0,1.4,0],zoom:1.04,
  hotspots:[
   {x:59,y:55,title:"Ângulo de visibilidade",body:"Não assumas que foste visto. Evita entrar no raio de manobra de equipamentos em movimento."},
   {x:74,y:69,title:"Zona de carga",body:"Mantém afastamento de paletes, garfos e mercadorias suspensas. Respeita a sinalização da instalação."}]},
 {theme:"ink",name:"IMPREVISTOS",label:"PROCEDIMENTOS",
  title:"quando<br>algo falha.",lead:"Perante uma anomalia, privilegia a segurança: imobiliza em condições adequadas, sinaliza, comunica e segue o plano de emergência.",
  context:"07 — RESPOSTA A ANOMALIAS",meta:"PARAR · PROTEGER · INFORMAR",object:"truck",
  caption:"VEÍCULO / CONDIÇÃO DE EMERGÊNCIA",camera:[9,4.5,10],target:[0,1.2,0],zoom:1,
  hotspots:[
   {x:53,y:75,title:"Imobilização",body:"Procura um local seguro, de acordo com as condições do trânsito e o procedimento da empresa."},
   {x:75,y:39,title:"Comunicação",body:"Comunica a situação pelos canais definidos. Não intervenhas num equipamento sem formação ou autorização."}]},
 {theme:"fire",name:"CHECKLIST",label:"ENCERRAMENTO",
  title:"sair<br>seguro.",lead:"A prevenção não termina na teoria. Confirma os elementos críticos antes de cada operação.",
  context:"08 — REVISÃO FINAL",meta:"VERIFICAR · REGISTAR · COMUNICAR",object:"truck",
  caption:"CAMIÃO / PREPARAÇÃO CONCLUÍDA",camera:[-9,5.2,11],target:[0,1.0,0],zoom:.97,
  hotspots:[],checklist:true}
];
const checks=[
 "Condições visíveis do veículo verificadas",
 "Carga distribuída e acondicionada conforme plano",
 "Amarração e pontos de ancoragem inspecionados",
 "Percursos e pessoas na zona de manobra controlados",
 "Anomalias comunicadas e procedimentos confirmados"
];
const qs=s=>document.querySelector(s);
const el={deck:qs("#deck"),stage:qs("#stage"),head:qs("#headline"),lead:qs("#lead"),
 chapter:qs("#chapter"),over:qs("#overline"),meta:qs("#meta"),counter:qs("#counter"),
 progress:qs("#progress-fill"),visual:qs("#visual-subject"),foot:qs("#foot-context"),
 hotspots:qs("#hotspot-zone"),fallback:qs("#image-fallback"),
 detail:qs("#detail"),dnum:qs("#detail-num"),dtitle:qs("#detail-title"),
 dbody:qs("#detail-body"),status:qs("#load-status"),panel:qs("#check-panel"),
 checks:qs("#checks"),result:qs("#check-result"),previous:qs("#previous"),
 next:qs("#next"),flash:qs("#slide-flash"),canvas:qs("#canvas3d")};
const safeMotion=matchMedia("(prefers-reduced-motion: reduce)").matches;
const animMs=safeMotion?0:.8;
let slide=0,busy=false,scene3D,camera,renderer,clock;
let look=new THREE.Vector3(0,1,0), models={},mixers={},nowName=null;
let ready=false;const actions={};
const ambient=new THREE.Color(0xffffff);
const known={truck:{size:.48,file:"./assets/truck.glb",image:"./assets/truck.png"},
 load:{size:2.08,file:"./assets/load.glb",image:"./assets/load.png"},
 forklift:{size:1.22,file:"./assets/forklift.glb",image:"./assets/forklift.png"},
 trailer:{size:.79,file:"./assets/trailer.glb",image:"./assets/trailer.png"}};
const loader=new GLTFLoader();
function animateTo(target,vars){
 if(typeof window.gsap!=="undefined" && !safeMotion)
  window.gsap.to(target,{...vars,ease:"power3.inOut"});
 else Object.assign(target,vars);
}
function initScene(){
 try{
  scene3D=new THREE.Scene();
  scene3D.add(new THREE.HemisphereLight(0xecebf1,0x444143,3.5));
  let key=new THREE.DirectionalLight(0xffffff,4.0);key.position.set(-5,12,8);scene3D.add(key);
  let fill=new THREE.DirectionalLight(0xffad74,2.1);fill.position.set(6,5,-8);scene3D.add(fill);
  camera=new THREE.PerspectiveCamera(38,1,.1,1000);
  camera.position.set(-9,5.4,11);
  renderer=new THREE.WebGLRenderer({canvas:el.canvas,antialias:true,alpha:true,powerPreference:"high-performance"});
  renderer.outputColorSpace=THREE.SRGBColorSpace;
  renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.35;
  renderer.setClearColor(0x000000,0);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,1.6));
  clock=new THREE.Clock();
  window.addEventListener("resize",resize);
  resize();
  for(const [name,config] of Object.entries(known)){
    loader.load(config.file,(gltf)=>{
      const group=new THREE.Group(),object=gltf.scene;
      const bounds=new THREE.Box3().setFromObject(object);
      const mid=bounds.getCenter(new THREE.Vector3());
      object.position.x-=mid.x;
      object.position.y-=bounds.min.y;
      object.position.z-=mid.z;
      group.add(object);scene3D.add(group);group.visible=false;
      group.scale.setScalar(.0001);
      models[name]={group,config,object};
      if(gltf.animations&&gltf.animations.length){
        const mixer=new THREE.AnimationMixer(object);
        actions[name]=[];
        for(const clip of gltf.animations){
         const action=mixer.clipAction(clip);action.setLoop(THREE.LoopOnce,1);
         action.clampWhenFinished=true;action.play();actions[name].push(action);
        }
        mixers[name]=mixer;
        mixer.setTime(0);
      }
      if(name===scenes[slide].object)changeModel(name,true);
      if(Object.keys(models).length===Object.keys(known).length){ready=true;el.status.textContent="CENA 3D OPERACIONAL";setTimeout(()=>{el.status.style.opacity=0},1600)}
      if(name===scenes[slide].object)el.stage.classList.add("render-ready");
    },undefined,(error)=>{
      console.error("Could not load",name,error);
      el.status.textContent="MODO DE IMAGEM / 3D INDISPONÍVEL";
      el.stage.classList.remove("render-ready");
    });
  }
  renderer.setAnimationLoop(frame);
 }catch(e){console.error(e);el.status.textContent="IMAGEM DE RESERVA ATIVA"}
}
function resize(){
 if(!renderer)return;
 const rect=el.canvas.getBoundingClientRect();
 const w=Math.max(1,rect.width),h=Math.max(1,rect.height);
 renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();
}
function frame(){
 if(!renderer)return;
 const dt=Math.min(.05,clock.getDelta());
 const s=scenes[slide];
 if(mixers[s.object]&&s.animate)mixers[s.object].update(dt);
 camera.lookAt(look);
 renderer.render(scene3D,camera);
}
function cameraGo(s,instant=false){
 const scale=1/(s.zoom||1);
 const pos={x:s.camera[0]*scale,y:s.camera[1]*scale,z:s.camera[2]*scale};
 const tar={x:s.target[0],y:s.target[1],z:s.target[2]};
 if(instant||safeMotion){
  camera.position.set(pos.x,pos.y,pos.z);look.set(tar.x,tar.y,tar.z);
 }else{
  animateTo(camera.position,{...pos,duration:1.25});
  animateTo(look,{...tar,duration:1.2});
 }
}
function changeModel(name,instant=false){
 if(!models[name])return;
 const prev=nowName;
 nowName=name;
 const current=models[name];
 if(prev&&prev!==name&&models[prev]){
  const old=models[prev];
  animateTo(old.group.scale,{x:.0001,y:.0001,z:.0001,duration:.32,
    onComplete:()=>{old.group.visible=false}});
 }
 current.group.visible=true;
 const dest=current.config.size;
 if(instant||safeMotion)current.group.scale.setScalar(dest);
 else animateTo(current.group.scale,{x:dest,y:dest,z:dest,duration:1.3});
 if(mixers[name]){
  mixers[name].setTime(0);
  for(const action of (actions[name]||[]))action.reset().play();
 }
}
function closeDetail(){el.detail.classList.remove("open")}
function showDetail(h,i){
 el.dnum.textContent=String(i+1).padStart(2,"0")+" / PONTO DE ATENÇÃO";
 el.dtitle.textContent=h.title;el.dbody.textContent=h.body;
 el.detail.classList.add("open");
 if(camera&&!safeMotion){animateTo(camera.position,{y:camera.position.y*.86,duration:.65})}
}
function displayHotspots(s){
 el.hotspots.replaceChildren();
 for(const [i,h] of (s.hotspots||[]).entries()){
  const b=document.createElement("button");b.className="hotspot";b.type="button";
  b.style.left=h.x+"%";b.style.top=h.y+"%";b.textContent=String(i+1).padStart(2,"0");
  b.setAttribute("aria-label","Inspecionar "+h.title);
  b.addEventListener("click",()=>showDetail(h,i));
  el.hotspots.append(b);
  if(!safeMotion&&window.gsap)window.gsap.fromTo(b,{scale:.1,opacity:0},{scale:1,opacity:1,delay:.55+i*.16,duration:.52,ease:"back.out(1.9)"});
 }
}
function makeChecks(){
 checks.forEach((text,i)=>{
  const lab=document.createElement("label");
  const input=document.createElement("input");input.type="checkbox";
  input.addEventListener("change",()=>{
   const n=[...el.checks.querySelectorAll("input")].filter(x=>x.checked).length;
   el.result.textContent=n+" / "+checks.length+" CONCLUÍDOS"+(n===checks.length?" — REVISÃO TERMINADA":"");
  });
  const span=document.createElement("span");span.textContent=text;
  lab.append(input,span);el.checks.append(lab);
 });
}
function setSlide(i,instant=false){
 if(i<0||i>=scenes.length||(!instant&&busy))return;
 const former=slide, s=scenes[i];slide=i;busy=!instant;
 closeDetail();
 const update=()=>{
  el.deck.classList.toggle("theme-fire",s.theme==="fire");
  el.deck.classList.toggle("theme-ink",s.theme!=="fire");
  el.chapter.textContent=String(i+1).padStart(2,"0")+" — "+s.name;
  el.over.textContent=s.label;el.head.innerHTML=s.title;el.lead.textContent=s.lead;
  el.meta.innerHTML='<span class="meta-index">'+String(i+1).padStart(2,"0")+' / CONCEITO</span><span>'+s.meta+'</span>';
  el.counter.textContent=String(i+1).padStart(2,"0")+" / "+String(scenes.length).padStart(2,"0");
  el.progress.style.width=((i+1)/scenes.length*100)+"%";
  el.visual.textContent=s.caption;el.foot.textContent=s.context;
  el.fallback.src=known[s.object].image;
  el.stage.classList.toggle("render-ready",Boolean(models[s.object]));
  el.panel.classList.toggle("active",Boolean(s.checklist));
  displayHotspots(s);
  el.previous.disabled=i===0;el.next.disabled=i===scenes.length-1;
  cameraGo(s,instant);changeModel(s.object,instant);
  if(!instant&&window.gsap&&!safeMotion){
   window.gsap.fromTo([el.head,el.lead],{y:38,opacity:0},
     {y:0,opacity:1,stagger:.13,duration:.72,ease:"power3.out"});
  }
 };
 if(!instant&&window.gsap&&!safeMotion){
  window.gsap.timeline().to(el.flash,{clipPath:"inset(0 0% 0 0)",duration:.27,ease:"power2.in"})
   .call(update).to(el.flash,{clipPath:"inset(0 0 0 100%)",duration:.4,ease:"power3.out"})
   .call(()=>{el.flash.style.clipPath="inset(0 100% 0 0)";busy=false});
 }else{update();busy=false}
}
function step(n){setSlide(slide+n)}
el.previous.addEventListener("click",()=>step(-1));
el.next.addEventListener("click",()=>step(1));
qs("#detail-close").addEventListener("click",closeDetail);
window.addEventListener("keydown",e=>{
 if(["ArrowRight","PageDown"," "].includes(e.key)&&!e.repeat){e.preventDefault();step(1)}
 if(["ArrowLeft","PageUp"].includes(e.key)&&!e.repeat){e.preventDefault();step(-1)}
 if(e.key==="Escape")closeDetail();
});
let touchX=0,touchY=0;
el.stage.addEventListener("touchstart",e=>{touchX=e.changedTouches[0].clientX;touchY=e.changedTouches[0].clientY},{passive:true});
el.stage.addEventListener("touchend",e=>{
 if(e.target.closest("button,label"))return;
 const dx=e.changedTouches[0].clientX-touchX,dy=e.changedTouches[0].clientY-touchY;
 if(Math.abs(dx)>55&&Math.abs(dx)>Math.abs(dy))step(dx<0?1:-1);
},{passive:true});
let lastWheel=0;
window.addEventListener("wheel",e=>{
 if(e.target.closest(".check-panel"))return;
 if(Date.now()-lastWheel<900||Math.abs(e.deltaY)<15)return;
 lastWheel=Date.now();step(e.deltaY>0?1:-1);
},{passive:true});
makeChecks();initScene();setSlide(0,true);
