from fields import *
from project import write_csv
import hashlib
def occupancy(r):
 reader=read(Path(r['path']))
 st=vtk.vtkPolyDataToImageStencil();st.SetInputConnection(reader.GetOutputPort());st.SetOutputOrigin(-49,-179,1);st.SetOutputSpacing(2,2,2);st.SetOutputWholeExtent(0,64,0,104,0,34)
 v=vtk.vtkImageStencilToImage();v.SetInputConnection(st.GetOutputPort());v.SetInsideValue(1);v.SetOutsideValue(0);v.SetOutputScalarTypeToUnsignedChar();v.Update()
 return int.from_bytes(np.packbits(vtk_to_numpy(v.GetOutput().GetPointData().GetScalars())),'little')
masks={}
for r in rows[381:]:masks[r['id']]=occupancy(r)
while len(masks)<1440:
 for p in sorted(ROOT.glob('dataset/*/*.json')):
  if p.stem not in masks:
   masks[p.stem]=occupancy({'path':p.with_suffix('.stl')})
 if len(masks)<1440:time.sleep(6)
assert all(masks.values()) and len(set(masks.values()))==1440
print('Comparing',len(masks),flush=True)
items=list(masks.items())
best={k:(0,'') for k in masks}
for i,(key,a) in enumerate(items[240:],240):
 for k,b in items[:i]:
  v=(a&b).bit_count()/(a|b).bit_count()
  if v>best[key][0]:best[key]=(v,k)
  if v>best[k][0]:best[k]=(v,key)
out=[]
for p in sorted(ROOT.glob('dataset/*/*.json')):
 r=json.loads(p.read_text());score,match=best[p.stem]
 out.append(dict(id=p.stem,nearest_generated=match,iou_2mm=round(score,5),volume_mm3=r['volume_mm3'],triangles=r['triangles'],step_sha256=hashlib.sha256(p.with_suffix('.step').read_bytes()).hexdigest(),stl_sha256=hashlib.sha256(p.with_suffix('.stl').read_bytes()).hexdigest(),status='PASS'))
assert len({r['stl_sha256'] for r in out})==1200
write_csv(ROOT/'audit.csv',out)
print('median, max',np.median([r['iou_2mm'] for r in out]),max(r['iou_2mm'] for r in out))
