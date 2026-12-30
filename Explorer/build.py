from pathlib import Path
import csv,json
import numpy as np
import vtk
from vtk.util.numpy_support import vtk_to_numpy
from scipy.ndimage import distance_transform_edt as edt
from PIL import Image
root=Path('D:/Sim_Jeb_Data/data')
ref=root/'processed/phase2_full'
grid=json.loads((ref/'grid_manifest.json').read_text())['global']
pitch=grid['stored_edge_length']/64
origin=np.array(grid['stored_origin'])+.5*pitch
def read(path):
 r=vtk.vtkOBJReader() if path.suffix=='.obj' else vtk.vtkSTLReader()
 r.SetFileName(str(path));r.Update()
 assert r.GetOutput().GetNumberOfPoints()>0,path
 return r
def sdf(r):
 st=vtk.vtkPolyDataToImageStencil();st.SetInputConnection(r.GetOutputPort());st.SetOutputOrigin(*origin);st.SetOutputSpacing(pitch,pitch,pitch);st.SetOutputWholeExtent(0,63,0,63,0,63)
 v=vtk.vtkImageStencilToImage();v.SetInputConnection(st.GetOutputPort());v.SetInsideValue(1);v.SetOutsideValue(0);v.SetOutputScalarTypeToUnsignedChar();v.Update()
 a=vtk_to_numpy(v.GetOutput().GetPointData().GetScalars()).reshape((64,)*3).T.astype(bool)
 return ((edt(~a)-edt(a))*pitch).astype('f')
def records():
 for r in csv.DictReader(open(root/'raw/all_bracket_metadata.csv',encoding='utf-8-sig',errors='replace')):
  i=r['id'];yield dict(id='OBJ_'+i,source='Original',category=r['category'],volume=float(r['volume']),title='Bracket '+i,path=str(root/f'raw/full_dataset/surfmesh_obj/{i}.obj'))
 for source,folder in [('V2',Path('../V2')),('V1',Path('../V1'))]:
  for r in csv.DictReader(open(folder/'manifest.csv')):
   yield dict(id=r['id'],source=source,category=r['category'],title=r.get('concept',r['category'].title()+' '+r['id'][-2:]),volume=float(r['volume_mm3']),path=str((folder/r['stl']).resolve()))
rows=list(records())
assert len(rows)==len(set(r['id'] for r in rows))==621
if __name__=='__main__':
 Path('sdf').mkdir(exist_ok=True)
 X=np.empty((621,64**3),'f')
 for i,r in enumerate(rows):
  if i<381:
   p=ref/'sdf/global'/(r['id'][4:]+'.npy')
   meta=json.loads(p.with_suffix('.json').read_text())
   assert meta['grid']==grid and meta['sign_convention']=='negative_inside' and meta['sdf_engine']=='trimesh_voxel'
   a=np.load(p).reshape((64,)*3)
   if i in (0,100,200,300):
    b=sdf(read(Path(r['path'])));print('crosscheck',i,((a<0)!=(b<0)).sum(),flush=True)
  else:
   p=Path('sdf')/(r['id']+'.npy')
   a=sdf(read(Path(r['path'])));np.save(p,a)
  assert a.shape==(64,)*3 and a.min()<0<a.max()
  X[i]=a.ravel()
  if i%100==0:print(i,flush=True)
 assert np.isfinite(X).all()
 X-=X.mean(0,dtype='d').astype('f')
 G=np.zeros((621,621))
 for start in range(0,X.shape[1],8192):
  B=X[:,start:start+8192].astype('d')
  G+=B@B.T
 del X
 stats={}
 for m in [501,621,381]:
  C=G-G[:m].mean(0)[None,:]-G[:,:m].mean(1)[:,None]+G[:m,:m].mean()
  w,u=np.linalg.eigh(C[:m,:m]);w=w[::-1];u=u[:,::-1]
  scores=C[:,:m]@u[:,:3]/np.sqrt(w[:3])
  scores*=np.sign(scores[np.abs(scores[:m]).argmax(0),np.arange(3)])
  assert np.allclose(scores[:m].T@scores[:m],np.diag(w[:3]),atol=.01)
  stats[str(m)]=(w[:3]/w.sum()*100).tolist()
  for row,pt in zip(rows,scores):
   for j,val in enumerate(pt):row[f'pc{j+1}_{m}']=round(float(val),5)
 print(stats)
 Path('variance.json').write_text(json.dumps(stats,indent=2))
 with open('scores.csv','w',newline='') as out:
  wr=csv.DictWriter(out,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)

