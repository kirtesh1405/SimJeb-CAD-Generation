from interface import *
def verify(s):
 assert len(s.Solids)==1 and s.isValid() and s.Volume>0,'solid'
 for x,y,r in BOLTS:
  faces=[f for f in s.Faces if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-r)<1e-5 and math.hypot(f.Surface.Center.x-x,f.Surface.Center.y-y)<.001]
  assert abs(sum(f.Area for f in faces)-2*math.pi*r*7.8486)<.001,('bolt',x,y)
 pins=[f for f in s.Faces if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-9.55675)<1e-5]
 assert len(pins)==2,'pin'
 for face in pins:
  assert abs(face.Area-2*math.pi*9.55675*6.35)<.001,'bearing'
  assert min((face.CenterOfMass-frame(eye(9.55675,y,6.35)).CenterOfMass).Length for y in (-17.4625,11.1125))<.001,'location'
