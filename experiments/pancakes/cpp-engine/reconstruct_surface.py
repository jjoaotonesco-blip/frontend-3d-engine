"""CPU volumetric reconstruction + software implicit-surface ray marcher.
This creates a smooth isosurface and a diagnostic PNG, NOT a ray/path tracer.
Requires numpy, scipy, scikit-image, Pillow. Outputs OBJ/PNG/stats per frame.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from skimage.measure import marching_cubes
from PIL import Image

SIZE = 96

def load_points(path):
    p = np.loadtxt(path, delimiter=',', skiprows=1, dtype=np.float64)
    if p.shape != (1728, 3) or not np.isfinite(p).all():
        raise ValueError(f'Bad points: {p.shape}')
    return p

def build_field(points):
    raw, _ = np.histogramdd(points, bins=SIZE, range=[[0, 1]]*3)
    field = gaussian_filter(raw.astype(np.float32), sigma=1.65, mode='constant')
    threshold = max(0.005, float(field.max()) * .16)
    if field.max() <= threshold:
        raise ValueError('Density iso-surface was empty')
    return field, threshold

def export_obj(field, threshold, path):
    verts, faces, normals, _ = marching_cubes(field, level=threshold, spacing=(1/(SIZE-1),)*3)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w') as f:
        f.write('# 3D particle-derived isosurface; preview, not production mesh\n')
        for x,y,z in verts: f.write(f'v {x:.7f} {y:.7f} {z:.7f}\n')
        for nx,ny,nz in normals: f.write(f'vn {nx:.7f} {ny:.7f} {nz:.7f}\n')
        for a,b,c in faces: f.write(f'f {a+1}//{a+1} {b+1}//{b+1} {c+1}//{c+1}\n')
    return len(verts), len(faces)

def render(field, level, target, centroid, wh=480):
    # Isosurface ray marching with cheap diffuse/specular shading.
    eye = np.array([1.37, 1.18, 1.48], dtype=float)
    center = np.array(centroid, dtype=float)
    forward = center-eye
    forward /= np.linalg.norm(forward)
    right = np.cross(forward, np.array([0,1,0]))
    right /= np.linalg.norm(right)
    up = np.cross(right,forward)
    yy,xx=np.mgrid[0:wh, 0:wh]
    u=(xx/(wh-1)-.5)*.23
    v=(.5-yy/(wh-1))*.23
    origins = center[None,None,:] -forward[None,None,:]*1.15 +u[...,None]*right+v[...,None]*up
    shape=(wh,wh)
    hit=np.zeros(shape,dtype=bool)
    hitpos=np.zeros((*shape,3),dtype=np.float32)
    for t in np.linspace(0,2.3,145):
        active=~hit
        if not active.any():
            break
        p=origins[active]+forward*t
        values=map_coordinates(field,[p[:,0]*(SIZE-1),p[:,1]*(SIZE-1),p[:,2]*(SIZE-1)],order=1,mode='constant',cval=0)
        inside=values>level
        loc=np.where(active)
        hit[loc[0][inside],loc[1][inside]]=True
        hitpos[loc[0][inside],loc[1][inside]]=p[inside]
    rgb=np.zeros((*shape,3),dtype=np.float32)
    rgb[:,:,0]=30+14*(yy/wh)
    rgb[:,:,1]=21+9*(yy/wh)
    rgb[:,:,2]=18+8*(yy/wh)
    if hit.any():
        p=hitpos[hit]
        e=.006
        grads=[]
        for axis in range(3):
            plus=p.copy();minus=p.copy()
            plus[:,axis]+=e;minus[:,axis]-=e
            valsplus=map_coordinates(field,[plus[:,k]*(SIZE-1) for k in range(3)],order=1,mode='constant',cval=0)
            valsminus=map_coordinates(field,[minus[:,k]*(SIZE-1) for k in range(3)],order=1,mode='constant',cval=0)
            grads.append((valsplus-valsminus)/(2*e))
        normal=np.stack(grads,axis=1)
        normal/=(np.linalg.norm(normal,axis=1,keepdims=True)+1e-8)
        normal=-normal
        light=np.array([-0.50,.78,.42])
        light/=np.linalg.norm(light)
        diff=np.maximum(0,(normal*light).sum(axis=1))
        halfv=light-forward;halfv/=np.linalg.norm(halfv)
        spec=np.maximum(0,(normal*halfv).sum(axis=1))**42
        color=np.stack([135+80*diff+110*spec,63+75*diff+105*spec,14+22*diff+50*spec],axis=1)
        rgb[hit]=np.clip(color,0,255)
    Image.fromarray(np.uint8(np.clip(rgb,0,255))).save(target)
    return int(hit.sum())

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('input',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    results=[]
    for n in range(5):
        points=load_points(args.input/f'frame_{n}.csv')
        field,threshold=build_field(points)
        vertices,faces=export_obj(field,threshold,args.output/f'surface_{n}.obj')
        pixels=render(field,threshold,args.output/f'surface_{n}.png',points.mean(axis=0))
        if vertices<80 or faces<80 or pixels<50:
            raise RuntimeError('Empty surface')
        results.append({'frame':n,'vertices':vertices,'triangles':faces,'foreground_pixels':pixels,'threshold':threshold})
    (args.output/'mesh_stats.json').write_text(json.dumps(results,indent=2)+'\n')
    print('SURFACE_PROOF',results,flush=True)

if __name__=='__main__':
    main()
