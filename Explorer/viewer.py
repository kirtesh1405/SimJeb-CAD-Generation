"""Read real OBJ and binary STL geometry on demand. No browser file paths are accepted."""
import json,struct,math
from pathlib import Path
from functools import lru_cache
import plotly.graph_objects as go
from flask import abort,send_file
ROOT=Path(__file__).resolve().parent.parent
V3=ROOT/'V3'
VIEWS={'iso':'Isometric','front':'Front','back':'Back','top':'Top','bottom':'Bottom','left':'Left','right':'Right'}
CAMERAS={'iso':((-0.91,-0.91,0.91),(0,0,1)),'front':((-1.54,0,0),(0,0,1)),
 'back':((1.54,0,0),(0,0,1)),'top':((0,0,1.54),(1,0,0)),'bottom':((0,0,-1.54),(-1,0,0)),
 'left':((0,1.54,0),(0,0,1)),'right':((0,-1.54,0),(0,0,1))}
def source_path(r):
 if r['source']=='Original':return Path(r['path'])
 return ROOT/r['source']/'dataset'/r['category']/(r['id']+'.stl')

def sketch_path(r):
 if r['source']=='V3':return V3/'Sketches'/(r['id']+'.svg')
 if r['source']=='V2':return ROOT/'V2/Sketches/Final'/(r['id']+'_final.png')
 return None

def asset(r,kind):
 mesh=source_path(r)
 if kind=='sketch':return sketch_path(r)
 if kind=='plan' and r['source']=='V3':return V3/'Plans'/(r['id']+'.json')
 if kind=='step' and mesh.suffix=='.stl':return mesh.with_suffix('.step')
 if kind=='mesh':return mesh
 if kind in ('iso','planview') and r['source']!='V3':
  return ROOT/'Explorer/assets/parts'/(r['id']+('_iso.webp' if kind=='iso' else '_plan.webp'))

def route_assets(server,parts):
 @server.get('/part/<key>/<kind>')
 def part_file(key,kind):
  r=parts.get(key)
  path=asset(r,kind) if r else None
  if not path or not path.is_file():abort(404)
  return send_file(path,as_attachment=kind in ('mesh','step','plan'),conditional=True)

@lru_cache(maxsize=6)
def read_mesh(path):
 vertices=[];triangles=[]
 if path.suffix.lower()=='.stl':
  data=path.read_bytes()
  count=struct.unpack_from('<I',data,80)[0]
  if len(data)!=84+count*50:raise ValueError('Invalid binary STL')
  indices={}
  for t in struct.iter_unpack('<12x9f2x',memoryview(data)[84:]):
   triangles.append(tuple(indices.setdefault(t[k:k+3],len(indices)) for k in (0,3,6)))
  vertices=list(indices)
 else:
  with path.open('rb') as stream:
   for line in stream:
    if line.startswith(b'v '):vertices.append(tuple(map(float,line.split()[1:4])))
    elif line.startswith(b'f '):
     ids=[int(s.split(b'/')[0])-1 for s in line.split()[1:]]
     triangles.extend((ids[0],ids[j],ids[j+1]) for j in range(1,len(ids)-1))
 if not vertices or not triangles:raise ValueError('No usable mesh')
 return (*zip(*vertices),*zip(*triangles))

@lru_cache(maxsize=6)
def shading(path,color):
 # Use the actual triangle normals, including tiny facets around the bores.
 x,y,z,ii,jj,kk=read_mesh(path)
 rgb=[int(color[i:i+2],16) for i in (1,3,5)]
 palette=['rgb('+','.join(str(min(255,round(c*f/100))) for c in rgb)+')' for f in range(151)]
 output=[]
 for a,b,c in zip(ii,jj,kk):
  u,v,w=x[b]-x[a],y[b]-y[a],z[b]-z[a]
  l,m,n=x[c]-x[a],y[c]-y[a],z[c]-z[a]
  nx,ny,nz=v*n-w*m,w*l-u*n,u*m-v*l
  length=math.sqrt(nx*nx+ny*ny+nz*nz) or 1.
  intensity=round(70+44*nz/length+24*nx/length-9*ny/length+12*abs(ny)/length)
  output.append(palette[max(32,min(145,intensity))])
 return output

def model(r,view,color):
 x,y,z,i,j,k=read_mesh(source_path(r))
 eye,up=CAMERAS[view]
 vec=lambda a:dict(zip('xyz',a))
 fig=go.Figure(go.Mesh3d(x=x,y=y,z=z,i=i,j=j,k=k,facecolor=shading(source_path(r),color),flatshading=True,
     lighting=dict(ambient=1,diffuse=.12,specular=.06,roughness=.65,fresnel=0,facenormalsepsilon=0,vertexnormalsepsilon=0),
     lightposition=dict(x=-220,y=-350,z=700),hoverinfo='skip',showscale=False))
 axis=dict(visible=False,showbackground=False)
 fig.update_layout(template='none',margin=dict(l=0,r=0,t=0,b=0),paper_bgcolor='#f4f8fa',
    uirevision=r['id']+view,scene=dict(aspectmode='data',dragmode='orbit',bgcolor='#f4f8fa',
    xaxis=axis,yaxis=axis,zaxis=axis,camera=dict(eye=vec(eye),up=vec(up),projection=dict(type='orthographic'))))
 return fig

def steps(r):
 if r['source']=='V2':
  return 'The final V2 plan defines the deck outline and openings. FreeCAD extruded the deck, added the pin supports and cut the bores.'
 if r['source']!='V3':
  return 'No source sketch was recorded for this part. The 3D view uses the original mesh.'
 p=json.loads(asset(r,'plan').read_text())
 extra=''
 if p['vaults']:extra=' Add '+str(sum(len(v['spans']) for v in p['vaults']))+' arch ribs from the two side profiles.'
 if p['upper']:extra=f" Raise the dark blue regions to {p['rise']} mm."
 return (f"Combine {p['names'][0]} and {p['names'][1]} around four fixed mounts. "
         f"Extrude the blue deck to 7.8486 mm.{extra} Fuse the orange cheeks (profile {p['cheek']+1}) and cut the 19.1135 mm pin bore.")
