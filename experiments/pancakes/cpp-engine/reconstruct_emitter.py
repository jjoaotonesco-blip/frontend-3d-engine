"""Deterministic particle density -> Marching Cubes OBJ + shaded diagnostic PNG.
This is a geometry preview, NOT a transmissive or refractive ray tracer.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter
from skimage.measure import marching_cubes
from PIL import Image, ImageDraw

GRID=100

def load_points(path):
    p=np.loadtxt(path,delimiter=',',skiprows=1,dtype=np.float64)
    if p.ndim!=2 or p.shape[1]!=3 or len(p)<100 or not np.isfinite(p).all():
        raise ValueError(f'Bad source data {path} {p.shape}')
    return p

def surface(points):
    raw,_=np.histogramdd(points,bins=GRID,range=[[0,1]]*3)
    field=gaussian_filter(raw.astype(np.float32),sigma=1.65,mode='constant')
    level=max(.001, float(field.max())*.15)
    verts,faces,normals,_=marching_cubes(field,level=level,spacing=(1/(GRID-1),)*3)
    if len(verts)<100 or len(faces)<150:
        raise RuntimeError(f'Unexpectedly small surface {len(verts)} vertices {len(faces)} triangles')
    return verts,faces,normals,level

def write_obj(verts,faces,normals,path):
    with path.open('w') as stream:
        stream.write('# Particle-density isosurface; preview mesh, not calibrated fluid geometry\n')
        for p in verts:stream.write('v %.7f %.7f %.7f\n'%tuple(p))
        for n in normals:stream.write('vn %.7f %.7f %.7f\n'%tuple(n))
        for a,b,c in faces:stream.write('f %d//%d %d//%d %d//%d\n'%(a+1,a+1,b+1,b+1,c+1,c+1))

def render(verts,faces,path):
    width,height=600,600
    img=Image.new('RGB',(width,height),(33,23,20))
    dr=ImageDraw.Draw(img)
    # Fixed orthographic camera makes frame-to-frame flow and accumulation comparable.
    eye=np.array([1.25,1.0,1.18]);look=np.array([.50,.52,.50]);direction=look-eye
    direction/=np.linalg.norm(direction)
    right=np.cross(direction,[0,1,0]);right/=np.linalg.norm(right)
    up=np.cross(right,direction)
    def project(p):
        delta=p-look
        return np.stack((width*.5+np.dot(delta,right)*(width/.76),height*.54-np.dot(delta,up)*(height/.82),np.dot(delta,direction)),axis=-1)
    # Pancake disks are a stylized collision reference, not a complete food renderer.
    discs=[]
    for layer in range(5):
        y=.11+.06*layer
        angles=np.arange(48)*np.pi/24
        ring=np.column_stack((.5+.28*np.cos(angles),np.full(48,y),.5+.28*np.sin(angles)))
        upper=ring.copy();upper[:,1]=y+.012
        lower=ring.copy();lower[:,1]=y-.028
        center=np.array([.5,y+.012,.5])
        for k in range(48):
            j=(k+1)%48
            discs.append((np.array([center,upper[k],upper[j]]),'cake_top'))
            discs.append((np.array([upper[k],lower[k],lower[j]]),'cake_side'))
            discs.append((np.array([upper[k],lower[j],upper[j]]),'cake_side'))
    light=np.array([-0.5,0.8,0.4]);light/=np.linalg.norm(light)
    primitives=[]
    for tri,material in discs:
        normal=np.cross(tri[1]-tri[0],tri[2]-tri[0]);normal/=np.linalg.norm(normal)+1e-10
        dot=float(max(0,np.dot(normal,light)))
        rgb=(int(100+65*dot),int(48+38*dot),int(22+20*dot)) if material=='cake_side' else (int(164+65*dot),int(94+64*dot),int(43+38*dot))
        xy=project(tri);primitives.append((float(xy[:,2].mean()),[tuple(map(float,p[:2])) for p in xy],rgb))
    for tri in verts[faces]:
        cross=np.cross(tri[1]-tri[0],tri[2]-tri[0]);cross/=np.linalg.norm(cross)+1e-10
        diffuse=max(0,float(abs(np.dot(cross,light))))
        rgb=(int(156+78*diffuse),int(75+76*diffuse),int(10+25*diffuse))
        xy=project(tri);primitives.append((float(xy[:,2].mean()),[tuple(map(float,p[:2])) for p in xy],rgb))
    primitives.sort(reverse=True,key=lambda v:v[0])
    for _,polygon,color in primitives:dr.polygon(polygon,fill=color)
    img.save(path)
    return len(primitives)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('input',type=Path);ap.add_argument('output',type=Path)
    args=ap.parse_args();args.output.mkdir(parents=True,exist_ok=True)
    diagnostics=[]
    for i in range(5):
        particles=load_points(args.input/f'frame_{i}.csv')
        verts,faces,normals,level=surface(particles)
        write_obj(verts,faces,normals,args.output/f'surface_{i}.obj')
        primitives=render(verts,faces,args.output/f'surface_{i}.png')
        diagnostics.append(dict(frame=i,particles=len(particles),vertices=len(verts),triangles=len(faces),raster_primitives=primitives,threshold=level))
        print('RECONSTRUCTED',diagnostics[-1],flush=True)
    (args.output/'mesh_stats.json').write_text(json.dumps(diagnostics,indent=2)+'\n')

if __name__=='__main__':main()
