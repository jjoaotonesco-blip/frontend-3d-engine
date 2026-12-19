const pptxgen=require("pptxgenjs");
const fs=require("fs"),path=require("path");
const deck=require("../examples/sst/deck.json");
const p=new pptxgen();p.layout="LAYOUT_WIDE";p.author="Frontend 3D Engine";p.subject=deck.title;
p.lang="pt-PT";p.title=deck.title;
const C={dark:"232E26",cream:"F7F6F0",ink:"232E26",light:"F0E8D2",accent:"C07030"};
const img="output/truck/isometric.png";fs.mkdirSync("output/exports",{recursive:true});
for(let i=0;i<deck.slides.length;i++){
 const d=deck.slides[i],s=p.addSlide(),dark=["cover","dark","closing"].includes(d.type);
 s.background={color:dark?C.dark:C.cream};
 const ink=dark?C.light:C.ink;const page=i+1;
 s.addText(d.kicker,{x:.7,y:.41,w:7,h:.27,fontFace:"Aptos",fontSize:12,bold:true,charSpacing:1.3,color:C.accent,margin:0});
 s.addShape(p.ShapeType.line,{x:.7,y:.79,w:11.92,h:0,line:{color:ink,transparency:65,width:.7}});
 const titleSize=d.type==="closing"?52:d.type==="cover"?48:45;
 const leftWide=d.visual==="truck"?7.0:11.6;
 const lines=d.title.split("\n");
 s.addText(d.title,{x:.69,y:d.type==="closing"?1.55:1.3,w:leftWide,h:d.type==="closing"?3.1:2.20,fontFace:"Aptos Display",fontSize:titleSize,bold:true,color:ink,breakLine:false,margin:0,valign:"mid",fit:"shrink"});
 s.addText(d.body,{x:.71,y:d.type==="closing"?5.0:3.58,w:d.visual==="truck"?6.5:10.7,h:1.08,fontFace:"Aptos",fontSize:21,color:ink,breakLine:false,margin:0,fit:"shrink"});
 if(Array.isArray(d.items)){
  const cols=d.items.length;
  const w=(11.85-(cols-1)*.19)/cols;
  d.items.forEach((v,j)=>{
   const x=.72+j*(w+.19);
   s.addShape(p.ShapeType.line,{x,y:5.45,w,h:0,line:{color:C.accent,width:1.4}});
   s.addText(String(j+1).padStart(2,"0"),{x,y:5.58,w:.65,h:.31,fontSize:13,bold:true,color:C.accent,margin:0});
   s.addText(v,{x,y:6.03,w:w-.09,h:.77,fontSize:16,bold:true,color:ink,breakLine:false,margin:0,fit:"shrink"});
  });
 }
 if(d.visual==="truck"&&fs.existsSync(img)){
  s.addImage({path:img,x:d.type==="cover"?7.6:7.95,y:d.type==="cover"?1.8:2.80,w:d.type==="cover"?4.7:4.35,h:d.type==="cover"?2.9:2.50,transparency:0});
 }
 s.addShape(p.ShapeType.line,{x:.7,y:6.96,w:11.92,h:0,line:{color:ink,transparency:65,width:.7}});
 s.addText("DEMONSTRAÇÃO · CONTEÚDO A VALIDAR",{x:.72,y:7.06,w:7,h:.20,fontFace:"Aptos",fontSize:9,color:ink,transparency:30,margin:0});
 s.addText(String(page).padStart(2,"0")+" / "+String(deck.slides.length).padStart(2,"0"),{x:11.65,y:7.06,w:.94,h:.20,fontFace:"Aptos",fontSize:10,color:ink,align:"right",margin:0});
}
p.writeFile({fileName:"output/exports/sst-mat-editable.pptx"});
