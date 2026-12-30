"""Plan generation and selection, in the local pin frame."""
import json,random,sys,math,itertools
from pathlib import Path
from shapely.geometry import Point,Polygon,box,mapping
from shapely.ops import unary_union
from shapely.affinity import scale
from PIL import Image,ImageDraw
from motifs import feet,spec,drawpath,arches
ROOT=Path(__file__).resolve().parents[1]
FAMILIES=['arch','beam','block','butterfly','flat','other']
EXTRA={
'beam':['AKD BNC','AGC BFD CD','AEC BD EMD','AQD BRC','AMC BMD EH','AC BC BD QR','AFRDC BK','AC BM MD CD','AQC BHD QH','AKC BHD KD'],
'arch':['AC BMD CD','AGC BFD CD','AFC BD CD','ABC CD','AEC BND CD','AD BM MC CD','AC BHD CD','AMC BNC CD','AKD BC CD','AQD CD'],
'block':['@ABDC -FIL','@ABHDC -FMQ','@AFCDGB -KMR','@ABDC -FRN','@AKCDHB -FQP','AGC BFD','@ABDC -QSN','@AFCDHB -FMNR','@AECDB -GNM','@AKCDNB -LPR'],
'butterfly':['@AFCDGB -LQRP','@AEKCDHGB -LMS','@AFLCDPGB -QSR','@AKCMDB BM','@AFQCDRGB -LSR','@AECDGB -IFQ','@AFCDHB -GJR','@AFCK @BNDG CM DM','@AEQCDHB -FKM -GNM','@ABM MC MD CD'],
'flat':['@ABDC -FQP','@ABDC -IGR -QSR','@AECDHB -KQRG','@ABNDC -FGM','@AECDHB -ICM -JDM','@ABDC -KSG','@ABDC -FQL -PRG','@ABDC -IJRL','@AKCDHB -FMS','@AFCDNB -GLR'],
'other':['AO BD OC OD','AX BY CD XC YD','AX YD BC XY','AKMNGD MC','AHKCD AE','AY YC YD BR','AKCHD EMH AE','AX XD BC','AO OD EC AB AE','AEC BHD OQ OR MF FM']}
PADS=[Point(p).buffer(13.6,quad_segs=4) for p in feet]
def motif(f,k):
 if k<20:return spec(f,k+1)[:2]
 return ('Study '+str(k+1),EXTRA[f][k-20])
def candidate(f,a,b,seed):
 rng=random.Random(seed)
 half=[];names=[];paths=[];warps=[]
 for i,k in enumerate([a,b]):
  label,code=motif(f,k);names.append(label);paths.append(code)
  warp=(rng.randint(-8,8),rng.randint(-7,6),rng.uniform(-.26,.28));warps.append(warp)
  w=rng.randint(16,27) if f=='block' else rng.randint(8,15)
  g=drawpath(code,w,i,warp)
  if f=='arch':g=g.union(box(-5,56,48,78) if i==0 else box(-10,-78,36,-56))
  half.append(g)
 deck=box(-32,-19,29,19)
 g=unary_union([deck,*PADS,*half]).buffer(1.25,quad_segs=1).buffer(-2.65,quad_segs=1)
 if g.geom_type!='Polygon':return
 g=g.buffer(1.4,quad_segs=1).simplify(.65)
 if not g.is_valid or g.geom_type!='Polygon':return
 g=Polygon(g.exterior,[h for h in g.interiors if Polygon(h).area>22])
 if not all(g.contains(Point(p).buffer(11)) for p in feet):return
 if not g.contains(box(-30,-18,27,18)):return
 upper=None;vaults=[]
 if f=='block':
  inset=g.buffer(-rng.randint(2,5),quad_segs=1)
  upper=inset.intersection(box(-50,-57,70,57)).difference(box(-60,-20,70,20))
  pieces=[p.simplify(.75) for p in getattr(upper,'geoms',[upper]) if p.area>150]
  if len(pieces)<2:return
  upper=unary_union(pieces)
 if f=='arch':
  for i,k in enumerate((a,b)):
   heights=arches[(k+seed)%20][0][:-1]+[11]
   top=[(12+50*j/(len(heights)-1),max(15,h) if j<len(heights)-1 else h) for j,h in enumerate(heights)]
   rib=rng.randint(6,10)
   bottom=[(62,5),(57,5)]+[(u,max(10,h-rib)) for u,h in reversed(top[1:-1]) if u<56]+[(18,6),(12,6)]
   poly=Polygon(top+bottom)
   if not poly.is_valid:return
   lo=rng.randint(-6,4);hi=rng.randint(17,25)
   spans=[(lo,hi)] if rng.random()<.35 else [(lo,lo+6),(hi-6,hi)]
   vaults.append(dict(profile=top+bottom,spans=spans))
 return dict(family=f,seed=seed,patterns=[a,b],names=names,codes=paths,warp=warps,cheek=rng.randrange(8),base=mapping(g),upper=mapping(upper) if upper else None,rise=rng.randint(18,32) if upper else 0,vaults=vaults)
def polygons(obj):
 if not obj:return []
 return [obj['coordinates']] if obj['type']=='Polygon' else obj['coordinates']
def mask(plan,size=1):
 im=Image.new('L',(92*size,56*size));d=ImageDraw.Draw(im)
 for key,col in [('base',1),('upper',2)]:
  for rings in polygons(plan[key]):
   for j,p in enumerate(rings):
    d.polygon([((46-y*.5)*size,(33-x*.5)*size) for x,y in p],fill=0 if j else col)
 return im
def select(f,limit=200):
 rng=random.Random(233+FAMILIES.index(f))
 pairs=list(itertools.permutations(range(30),2));rng.shuffle(pairs)
 pool=[]
 for a,b in pairs:
  p=candidate(f,a,b,rng.randrange(100000000))
  if p:
   data=mask(p).point(lambda v:255 if v else 0).convert('1').tobytes()
   pool.append((p,int.from_bytes(data,'little')))
  if len(pool)>=570:break
 print('pool',f,len(pool),flush=True)
 assert len(pool)>=limit
 near=[1.]*len(pool)
 for n in range(limit):
  idx=max(range(len(pool)),key=near.__getitem__)
  p,m=pool[idx];p['plan_novelty']=round(near[idx],5)
  name=f'V3_{f}_{n+1:03}'
  p['id']=name
  (ROOT/'Plans'/(name+'.json')).write_text(json.dumps(p))
  near[idx]=-1
  for j,(q,bits) in enumerate(pool):
   if near[j]>0:
    dist=(m^bits).bit_count()/(m|bits).bit_count()
    near[j]=min(near[j],dist)
 print('selected',f,n+1,p['plan_novelty'],flush=True)
if __name__=='__main__':
 for f in sys.argv[1:] or FAMILIES:select(f)

