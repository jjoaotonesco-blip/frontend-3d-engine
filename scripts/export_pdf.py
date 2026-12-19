"""Static vector-text PDF export. Matches deck content, not a visual replica of HTML."""
from pathlib import Path
import json
import fitz
root=Path(__file__).resolve().parents[1]
spec=json.loads((root/"examples/sst/deck.json").read_text())
regular="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
bold="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
dest=root/"output/exports"
dest.mkdir(parents=True,exist_ok=True)
doc=fitz.open()
W,H=960,540
for index,spec_slide in enumerate(spec["slides"]):
 page=doc.new_page(width=W,height=H)
 dark=spec_slide["type"] in ("cover","dark","closing")
 bg=(.137,.18,.149) if dark else (.969,.965,.941)
 ink=(.94,.91,.84) if dark else (.13,.18,.15)
 orange=(.75,.44,.19)
 page.draw_rect(page.rect,color=bg,fill=bg)
 page.insert_font(fontname="MatSans",fontfile=regular)
 page.insert_font(fontname="MatBold",fontfile=bold)
 page.draw_line((50,64),(910,64),color=ink,width=.6)
 page.draw_line((50,504),(910,504),color=ink,width=.6)
 page.insert_text((51,49),spec_slide["kicker"],fontname="MatBold",fontsize=13,color=orange)
 title=spec_slide["title"].replace("\n"," ").replace("—","-")
 # Keep text native in PDF and provide fixed-wrapping text layout.
 title_rect=fitz.Rect(50,102,900 if spec_slide["type"]!="cover" else 610,246)
 spare=page.insert_textbox(title_rect,title,fontname="hebo",fontsize=47,lineheight=1.05,color=ink)
 if spare<0:page.insert_textbox(title_rect,title,fontname="hebo",fontsize=37,lineheight=1.05,color=ink)
 page.insert_textbox(fitz.Rect(52,300,550 if spec_slide["type"] in ("cover","technical") else 870,365),spec_slide["body"],
                     fontname="MatSans",fontsize=22,lineheight=1.3,color=ink)
 image_path=root/"output/truck/isometric.png"
 if image_path.exists() and spec_slide["type"] in ("cover","technical"):
  page.insert_image(fitz.Rect(570,234,922,434),filename=str(image_path),keep_proportion=True)
 for j,v in enumerate(spec_slide.get("items",[])):
  x=52+j*(165 if spec_slide["type"]=="technical" else 215)
  if spec_slide["type"]=="technical":
   continue
  page.draw_line((x,393),(x+186,393),color=orange,width=2)
  page.insert_text((x,411),f"{j+1:02d}",fontname="hebo",fontsize=16,color=orange)
  page.insert_textbox(fitz.Rect(x,420,x+187,484),v,fontname="helv",fontsize=14,color=ink)
 page.insert_text((52,521),"DEMONSTRAÇÃO — NÃO SUBSTITUI PROCEDIMENTOS OFICIAIS",fontsize=8,color=ink)
 page.insert_text((853,521),f"{index+1:02d} / {len(spec['slides']):02d}",fontsize=9,color=ink)
doc.save(dest/"sst-mat-static.pdf",garbage=4,deflate=True)
print(dest/"sst-mat-static.pdf",len(doc),"pages")
