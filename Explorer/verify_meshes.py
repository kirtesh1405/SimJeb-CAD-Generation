from pathlib import Path
from viewer import read_mesh,source_path
from layout import data
import csv,hashlib,xml.etree.ElementTree as et
base=Path('../V3')
for r in csv.DictReader(open(base/'audit.csv')):
 p=base/'dataset'/r['id'].split('_')[1]/r['id']
 for ext in ('stl','step'):
  assert hashlib.sha256(p.with_suffix('.'+ext).read_bytes()).hexdigest()==r[ext+'_sha256']
 for e in et.parse(base/'Sketches'/(r['id']+'.svg')).iter():
  if 'points' in e.attrib:
   for pair in e.attrib['points'].split():
    a,b=map(float,pair.split(','));assert 0<a<910 and 0<b<366
print('Checksums and sketch bounds passed',flush=True)
for i,r in enumerate(reversed(data['rows'])):
 x,y,z,a,b,c=read_mesh(source_path(r))
 assert min(map(min,[a,b,c]))>=0 and max(map(max,[a,b,c]))<len(x)
 if i%300==0:print(i,flush=True)
print('All 1821 mesh files parsed and indices checked')
