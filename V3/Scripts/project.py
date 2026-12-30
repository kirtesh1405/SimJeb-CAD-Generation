"""Project all parts into five PCA bases on the same global physical grid."""
from fields import *
import hashlib
from scipy.linalg import eigh
def write_csv(dest,items):
 with dest.open('w',newline='',encoding='utf8') as stream:
  wr=csv.DictWriter(stream,fieldnames=items[0].keys());wr.writeheader();wr.writerows(items)
def index():
 records=[]
 for p in sorted(ROOT.glob('dataset/*/*.json')):
  r=json.loads(p.read_text())
  for key in ['step','stl','sketch','plan']:
   assert (ROOT/r[key]).stat().st_size>0
  records.append(r)
  rows.append(dict(id=r['id'],source='V3',category=r['category'],title=r['concept'],volume=r['volume_mm3'],path=str(ROOT/r['stl'])))
 assert len(set(r['id'] for r in rows))==len(rows)==1821
 write_csv(ROOT/'manifest.csv',records)
def run():
 index()
 X=np.empty((len(rows),64**3),dtype='f')
 signatures=set()
 for i,r in enumerate(rows):
  if i<381:p=ref/'sdf/global'/(r['id'][4:]+'.npy')
  elif i<621:p=EXP/'sdf'/(r['id']+'.npy')
  else:p=ROOT/'sdf'/(r['id']+'.npy')
  X[i]=np.load(p).ravel()
  sig=hashlib.sha256(np.packbits(X[i]<0)).digest()
  if i>=621:assert sig not in signatures,r
  signatures.add(sig)
 print('unique occupancy masks',len(signatures),flush=True)
 X-=X.mean(0,dtype='d').astype('f')
 gram=np.zeros((len(rows),len(rows)))
 for i in range(0,64**3,8192):
  block=np.ascontiguousarray(X[:,i:i+8192],dtype='d')
  gram+=block@block.T
  if i%65536==0:print('gram',i,flush=True)
 del X
 stats={}
 for m in [381,501,621,1581,1821]:
  idx=np.r_[0:381,621:1821] if m==1581 else np.arange(m)
  means=gram[:,idx].mean(1)
  C=gram[:,idx]-means[:,None]-means[idx][None,:]+means[idx].mean()
  B=C[idx]
  w,u=eigh(B,subset_by_index=[m-3,m-1])
  w=w[::-1];u=u[:,::-1]
  scores=C@u/np.sqrt(w)
  scores*=np.sign(scores[idx][np.abs(scores[idx]).argmax(0),np.arange(3)])
  assert np.allclose(scores[idx].T@scores[idx],np.diag(w),atol=.1)
  assert np.allclose(scores[idx].mean(0),0,atol=.001)
  stats[str(m)]=(100*w/np.trace(B)).tolist()
  for r,pt in zip(rows,scores):
   for j,v in enumerate(pt):r[f'pc{j+1}_{m}']=round(float(v),5)
  print(m,stats[str(m)],flush=True)
 write_csv(ROOT/'scores.csv',rows)
 (ROOT/'variance.json').write_text(json.dumps(stats,indent=2))
if __name__=='__main__':run()
