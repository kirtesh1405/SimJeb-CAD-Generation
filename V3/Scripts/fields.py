from pathlib import Path
import os,sys,time,csv,json
ROOT=Path(__file__).resolve().parents[1]
EXP=ROOT.parent/'Explorer'
os.chdir(EXP);sys.path.insert(0,str(EXP))
from build import read,sdf,np,vtk,vtk_to_numpy,rows,ref
def compute():
 start=time.time()
 done=set()
 while len(done)<1200:
  for p in ROOT.glob('dataset/*/*.json'):
   if p.stem in done:continue
   target=ROOT/'sdf'/(p.stem+'.npy')
   if not target.exists() or p.stat().st_mtime>target.stat().st_mtime:
    a=sdf(read(p.with_suffix('.stl')))
    assert a.min()<0<a.max() and np.isfinite(a).all()
    np.save(target,a)
   done.add(p.stem)
   if len(done)%100==0:print('SDF',len(done),round(time.time()-start),flush=True)
  if len(done)<1200:time.sleep(4)
if __name__=='__main__':compute()
