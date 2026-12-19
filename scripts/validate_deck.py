"""Ensure three deliverables, PPTX with text shapes, PDF page count and HTML slide count."""
import json,re,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parents[1]
spec=json.loads((root/"examples/sst/deck.json").read_text())
n=len(spec["slides"])
html=(root/"dist/index.html").read_text()
assert html.count('class="slide ')==n,(html.count('class="slide '),n)
with zipfile.ZipFile(root/"output/exports/sst-mat-editable.pptx") as z:
 slides=[p for p in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml",p)]
 assert len(slides)==n,(len(slides),n)
 ns={"a":"http://schemas.openxmlformats.org/drawingml/2006/main"}
 for path in slides:
  t=ET.fromstring(z.read(path))
  texts=[e.text for e in t.findall(".//a:t",ns) if e.text]
  assert len(texts)>=4,(path,texts)
import fitz
doc=fitz.open(root/"output/exports/sst-mat-static.pdf")
assert len(doc)==n,(len(doc),n)
assert all(len(p.get_text().strip())>120 for p in doc)
print("VALIDATED",n,"native PPTX-text slides and PDF pages; render/overlap inspection pending")
