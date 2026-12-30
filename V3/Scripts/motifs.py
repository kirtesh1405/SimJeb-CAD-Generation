# Plan sketches. A,B at the saddle, C,D at the feet. / separates opposite wings.
# Words describe strokes, @ fills a polygon, - subtracts a closed opening.
plans={
'beam':"""
Forked spine|AM MCD MD|11
Crossed ties|AD BC|10
Twin rails|AC BD|13
K truss|AC MB MD CM|8
Inverted fan|AC AD|12
Diamond bridge|ALPRLA LPC RD|9
Dogleg pair|AEC BHD|10
Scissor frame|AEC BHD EH AD|8
Warren truss|AC BD AHDC FC|8
Single elbow|AGD DC|13
Double Y|AF BF FC FD|12
Vierendeel|AC BD EH QR|8
Cantilever comb|BC CD AFB FQ|10
Split ladder|AEC BHD EMH QMR|8
Outrigger|AKC BLNDC|11
Woven rails|AHRD BEQC|9
Tied bow|AQC BRD CD QJR|8
Offset mast|BMC MD / ANC ND|14
Alternating brace|AC BD AD / AC BD BC|10
Spider|AKM BNM MKC MND MN|8
""",
'flat':"""
Keystone|@ABDC|7
Long oval slot|@ABDC -FQRG|5
Twin bays|@AECDHB -IFQK -GJNR|6
Offset paddle|@AEHDC|8
Notched shield|@ABHDPMLCE|5
Hourglass plate|@AFCDGB|7
Crescent edge|@ABJNDCKE -IMQK|6
Split tail|@ABDMCA|8
Window frame|@ABDC -KNRQ|5
Swept blade|@ABHDCQ|7
Chevron cut|@ABDC -FQMRG|9
Hexagonal deck|@AECDHB -FQRJ|5
Crowned slot|@ABDC -IFMGRQ|7
Stepped flange|@ABJNDRQCKI -FQRG|6
Pillar pair|@ABDC -IFQK -GJNR -FLPG|4
Triangular portal|@AECDHB -IJQ|5
Sail plate|@ABHDC -FQNH|6
Diagonal neck|@AFCDBN / @AKCDGB|7
Folded ribbon|@AEQRHB CD / @ABRMQC BD|6
Asymmetric tray|@ABDC / @AFCDGB -MQS|8
""",
'butterfly':"""
Swallowtail|@AFCDGB CD|6
Four petals|@AKCQA @BGDRH CD|9
Monarch|@AFCDGB -FQRG|8
Lobed tips|@AEKCDNHB|5
Tied waist|@AMCDMB AM BM CD|12
Forked wings|@AFQC @BGDR CR QD|8
Emperor|@AFLCDPGB -KQSRN|10
Split feathers|@AFKC @BGND CM DM|9
Wing veins|@AKCDNB AKM BNM MS -FKM -GMN|6
Gull|@AECDHB -IQMJ -QSR CD|9
Dovetail|@AKQCDRNB -FQRG|7
Reverse sweep|@AELCDPHB|6
Pinched kite|@ABGMFC CD MD|10
Lacewing|AFKC BGN DNG CD QMR KMN|8
Double scallop|@AFKQCDRNGB -KNRQ|6
Fan lobes|@AMCD AM BNDC BMD|11
Split membrane|@AFKCDNGB -KMS -MNR|8
Offset wing|@AFCDHB / @AECDGB|7
Two stage wing|@AEQCDRHB EQ HR|9
Flared delta|@AECDHB -FQMRG CD|9
""",
'other':"""
Annular hub|AO BO OC OD|10
Infinity|AX BY XC YD XY|8
Orbit|AO OC OD BE EC|8
Planetary|AO BO OC OD OM XQ YR|7
Honeycomb|AKFLKA BGNPG NLK QR CQ RD KQ NR|7
Lightning|AHKDC|13
S bend|AEHQCD QR|11
Nested triangles|AC AD CD BM MR MQ QR|8
Greek key|AECDHKNM|10
Tuning fork|AM MKC MND|12
Chain drive|AX XD DY YC AEH BHD|10
Windmill|AEM MHB MQC MRD|9
Trefoil|AX YC OD BD HC EA XQ|9
Zigzag loop|AKNHDCQFA|9
Twin oars|@AEQK @BHRN KC ND|10
Pinwheel|AFM MRD BHM MKC / AEM MND BGM MQC|10
Offset halo|AX XC XD / BY YC YD|12
Polygon wheel|AK KFLNHRSQK RD QC FM MS|8
Cross lattice|AEHDC EDR BHQC|8
Bypass loop|AEC CD DHB AO OD|9
""",
'arch':"""
Roman vault|AC BD CD|9
Lancet|AM MC MD CD|10
Parallel vaults|AC BD CD|12
Tied span|AD BC CD EH|8
Flying buttress|AKC BND CD|10
Stepped crown|AD CD|12
Double hump|AEC BHD EH CD|9
Low bow|AEC BHD CD|10
High shoulder|AC BD QMR CD|9
Twin lancets|AM BM MC MD CD|10
Open arcade|AC BD CD EH|8
Center keel|AECDHB|11
Split radius|BC CD|12
Sawtooth bridge|AC AD CD|10
Bent arch|AKC BND CD|8
Long gallery|AC BD CD EH|12
Forked apex|AKMNDC|11
Ribbed shell|@ABDC|5
Saddle bridge|AC BD CD AD|9
Unequal spans|AC BD CD / AM MC MD CD|11
""",
'block':"""
Pyramid steps|@ABDC|13
Deep channel|AC BD CD|23
Central pier|AM BM MC MD|28
Blind courtyard|@ABDC -IJQQ|18
Diagonal ridge|AD BC|24
Twin towers|AKC BND CD|20
Split wedge|@ABDMCA|15
Cast elbow|AC CD|29
Honeycomb plinth|@ABDC -KMQ -MNR|16
Cantilever shelf|@AECDHB|10
Offset spine|BC CD|25
Bastion|@AKCDNB|18
Crenellated deck|@ABDC|9
Portal block|@ABDC -FQRG|21
Double terrace|@ABDC -FQRG|15
Diamond pedestal|@ABDC -KMS|17
Tapered buttress|@AFCDGB|22
Helical step|@ABDC / @AKCDNB|13
Twin trenches|AC BD MS CD BM|16
Split mass|@AECDGB / @AFCDHB|19
"""}
# Each arch has a longitudinal crown profile, rib locations and thickness.
arches=[
([40,39,36,31,23,5],[5],14),([52,38,26,14,5],[15],13),
([36,35,29,18,5],[-3,27],8),([32,30,24,16,6],[9],21),
([50,33,20,13,5],[-4,22],10),([42,42,28,28,14,5],[8],18),
([30,22,13,25,28,20,6],[16],13),([19,19,17,14,10,5],[9],25),
([47,46,44,38,26,5],[12],12),([45,32,20,9,5],[0,24],9),
([37,36,32,25,20,5],[7],20),([55,48,36,20,5],[18],9),
([24,33,34,28,15,5],[8],15),([44,28,33,14,19,5],[14],12),
([25,38,43,37,25,5],[2,24],9),([28,28,28,27,25,5],[12],18),
([48,22,14,10,5],[7],24),([38,37,32,23,5],[-3,11,25],7),
([22,19,24,36,28,5],[10],16),([46,45,32,13,5],[11],15)]
blocks=['@ABRQ @ABNK','AC BD','FMG MS','KN NR QK','AD','KC ND','AK MQ BR','AC','KMN MS','@AEHB EH','BC QR','@KNRQ','EI FQ GR HJ','AC BD KN','KN QR','KMRNK','FMG MC MD','AHR / BEQ','MS KN','@AEQ / @BHR']
from shapely.geometry import LineString,Point,Polygon,box
from shapely.ops import unary_union
from shapely.affinity import scale
from shapely import make_valid
feet=[(0,74.02828),(52.07119,74.02828),(-4.49599,-74.02837),(33.60487,-74.02833)]
def spec(f,n):
 name,plan,w=plans[f].strip().splitlines()[n-1].split('|')
 return name,plan,int(w)
def clean(g):
 return g.buffer(0).buffer(1.05,quad_segs=1).buffer(-2.1,quad_segs=1).buffer(1.05,quad_segs=1).simplify(.38,preserve_topology=True)
def drawpath(code,w,side,warp=(0,0,0)):
 dx,dz,splay=warp
 c,d=feet[side*2:side*2+2]
 pts=dict(A=(-21,13),B=(24,13),C=(c[0],74),D=(d[0],74),E=(-26,33),F=(0,30),G=(19,30),H=(45,33),I=(-11,28),J=(32,28),K=(-10,45),L=(6,44),M=(12,42),N=(35,45),P=(22,44),Q=(3,60),R=(31,60),S=(16,67),X=(0,45),Y=(27,45),O=(13,44))
 for key,(x,y) in pts.copy().items():
  if key not in "ABCD":pts[key]=(x+dx+(x-13)*splay,y+dz)
 words=code.split('/')[-1 if side else 0].split()
 add=[];sub=[]
 for token in words:
  p=[pts[a] for a in token.strip('@-')]
  if token.startswith(('@','-')):
   g=Polygon(p).buffer(0)
   (sub if token[0]=='-' else add).append(g)
  else:add.append(LineString(p).buffer(w/2,quad_segs=2))
 for a,r in [('O',21),('X',14),('Y',14)]:
  if a in ''.join(words):
   circle=Point(pts[a]);add.append(circle.buffer(r+3,quad_segs=7));sub.append(circle.buffer(r-4,quad_segs=6))
 g=unary_union(add).difference(unary_union(sub))
 return scale(g,yfact=-1 if side else 1,origin=(0,0))
def layout(f,n):
 name,code,w=spec(f,n)
 height= w if f in ['flat','block'] else (5.1 if f=='arch' else 6+(n*3%7))
 width= w if f!='block' else 18+n%4*3
 deck=box(-32,-19,30,19)
 pads=[Point(p).buffer(12.8,quad_segs=6) for p in feet]
 base=clean(unary_union([deck,*pads]+[drawpath(code,width,i) for i in (0,1)]))
 if base.geom_type!='Polygon':
  for part in sorted(base.geoms,key=lambda t:-t.area)[1:]:
   if part.area<65:continue
   from shapely.ops import nearest_points
   target=max(base.geoms,key=lambda t:t.area) if base.geom_type!='Polygon' else base
   base=base.union(LineString(nearest_points(target,part)).buffer(5,quad_segs=2))
  if base.geom_type!='Polygon':base=max(base.geoms,key=lambda t:t.area)
 upper=None
 if f=='block':
  upper=clean(unary_union([drawpath(blocks[n-1],14+n%3*4,i) for i in (0,1)]).intersection(base.buffer(-1)).difference(box(-60,-20,70,20)).intersection(box(-50,-60,70,60)))
 return base,height,upper
def profile(n,i):
 heights,xs,width=arches[n-1]
 if n==20 and i:heights=[20,28,25,16,5]
 top=[(12+62*j/(len(heights)-1),h) for j,h in enumerate(heights)]
 bottom=[(u,max(1,h-8-n%4)) for u,h in reversed(top)]
 if n in [4,7,11,16]:bottom=[(74,1),(60,1),(55,10),(38,14),(36,1),(31,1),(28,13),(12,15)]
 return top+bottom
