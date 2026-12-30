from plans import ROOT,polygons,FAMILIES
from interface import *
from verify import verify
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
import MeshPart,Mesh,json,time,sys,os
from functools import lru_cache

def sketch(p):
 def path(seq,xy,color):
  pts=' '.join('%.2f,%.2f'%xy(x,y) for x,y in seq)
  return f'<polygon points="{pts}" fill="{color}" stroke="#184360" stroke-width="1.1"/>'
 def circle(x,y,r,col):
  return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="#163f5c" stroke-width="1.2"/>'
 zoom=2.52 if p['vaults'] else 2.91
 xy=lambda x,y:(305-zoom*y,(175 if p['vaults'] else 202)-zoom*x)
 out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 910 366" width="910" height="366"><rect width="100%" height="100%" fill="#f6f9fc"/>']
 for key,col in [('base','#74b6c8'),('upper','#246081')]:
  for rings in polygons(p[key]):
   for j,ring in enumerate(rings):out.append(path(ring,xy,'#f6f9fc' if j else col))
 for x,y,r in FEET:out.append(circle(*xy(x,y),r*zoom,'white'))
 for y in (-14.2875,14.2875):out.append(path([(-31,y-3.175),(-31,y+3.175),(25,y+3.175),(25,y-3.175)],xy,'#f2a34f'))
 side=lambda x,z:(740+3.38*x,270-3.38*z)
 out.append(path([(-32,0),(30,0),(30,7.8486),(-32,7.8486)],side,'#74b6c8'))
 out.append(path(CHEEKS[p['cheek']],side,'#f2a34f'))
 out.append(circle(*side(*PIN),(15+p['cheek']%4*.85)*3.38,'#f2a34f'))
 out.append(circle(*side(*PIN),9.55675*3.38,'white'))
 for i,v in enumerate(p['vaults']):
  for a,b in v['spans']:
   s=1-2*i
   out.append(path([(a,s*12),(b,s*12),(b,s*62),(a,s*62)],xy,'#306485'))
  out.append(path(v['profile'],lambda u,z:(305-s*zoom*u,336-z*1.15),'#306485'))
 out.append('</svg>')
 (ROOT/'Sketches'/(p['id']+'.svg')).write_text(''.join(out))
def slab(rings,z,h,holes=False):
 poly=orient(Polygon(rings[0],rings[1:]))
 wires=[Part.makePolygon([V(x,y,z) for x,y in ring.coords]) for ring in (poly.exterior,*poly.interiors)]
 if holes:
  for x,y,r in FEET:
   wire=Part.Wire(Part.makeCircle(r,V(x,y,z)));wire.reverse();wires.append(wire)
 return Part.Face(wires).extrude(V(0,0,h))
@lru_cache(None)
def cheeks(j):
 y=11.1125
 web=prism([(x,y,z) for x,z in CHEEKS[j]],(0,6.35,0))
 lug=eye(15+j%4*.85,y,6.35).fuse(web).cut(eye(9.55675,y-1,9)).removeSplitter()
 twin=lug.copy();twin.translate(V(0,-28.575,0))
 return lug,twin
def build(p):
 deck=slab(polygons(p['base'])[0],0,7.8486,True)
 parts=[c.copy() for c in cheeks(p['cheek'])]
 for rings in polygons(p['upper']):parts.append(slab(rings,6,p['rise']-6))
 for i,v in enumerate(p['vaults']):
  for lo,hi in v['spans']:
   parts.append(prism([(lo,(1-2*i)*u,z) for u,z in v['profile']],(hi-lo,0,0)))
 return frame(deck.multiFuse(parts).removeSplitter())
def run(name):
 p=json.loads((ROOT/'Plans'/(name+'.json')).read_text())
 d=ROOT/'dataset'/p['family'];d.mkdir(exist_ok=True)
 dest=d/name;meta=dest.with_suffix('.json')
 if meta.exists():return
 sketch(p)
 s=build(p);verify(s)
 s.Solids[0].exportStep(str(dest)+'.step')
 check=Part.read(str(dest)+'.step');verify(check)
 assert abs(check.Volume-s.Volume)<s.Volume*1e-6,'volume'
 mesh=MeshPart.meshFromShape(Shape=s,LinearDeflection=.07,AngularDeflection=.2,Relative=False)
 mesh.write(str(dest)+'.stl')
 m=Mesh.Mesh(str(dest)+'.stl')
 assert m.isSolid() and m.countComponents()==1 and not m.hasSelfIntersections(),'mesh'
 assert abs(abs(m.Volume)/s.Volume-1)<.005,'stl volume'
 r=dict(id=name,category=p['family'],concept=' + '.join(p['names']),volume_mm3=round(s.Volume,3),triangles=m.CountFacets,plan_novelty=p['plan_novelty'],cheek=p['cheek'],step='dataset/'+p['family']+'/'+name+'.step',stl='dataset/'+p['family']+'/'+name+'.stl',sketch='Sketches/'+name+'.svg',plan='Plans/'+name+'.json')
 meta.write_text(json.dumps(r,indent=2))
if __name__=='__main__':
 jobs=[f'V3_{f}_{n:03}' for n in range(1,201) for f in FAMILIES]
 if sys.argv[1]=='pilot':jobs=jobs[:6]
 else:jobs=jobs[int(sys.argv[1])::int(sys.argv[2])]
 for job in jobs:
  t=time.time()
  try:run(job);print('OK',job,round(time.time()-t,2),flush=True)
  except Exception as e:print('FAIL',job,repr(e),flush=True)

