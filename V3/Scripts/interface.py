"""Reference 0, dimensions in mm. Geometry constructed in the pin frame."""
import math
import FreeCAD as App, Part
V=App.Vector
ANGLE=math.degrees(math.atan(.030366674))
MID=-74.02828
PIN=(-23.18126,44.7246)
BOLTS=[(0,0,5.334),(52.0472,1.5805,5.1562),(0,-148.1249,5.1562),(38.0833,-146.9684,5.1562)]
def local(x,y,r):
 a=math.radians(ANGLE)
 return x*math.cos(a)+y*math.sin(a),y*math.cos(a)-x*math.sin(a)-MID,r
FEET=list(map(lambda f:local(*f),BOLTS))
def prism(points,delta):
 return Part.Face(Part.makePolygon([V(*p) for p in points+[points[0]]])).extrude(V(*delta))
def plate(points,h,z=0):
 return prism([(x,y,z) for x,y in points],(0,0,h))
def disk(x,y,r,h,z=0):
 return Part.makeCylinder(r,h,V(x,y,z))
def link(a,b,w,h):
 x,y=a;u,v=b
 k=w/2/math.hypot(u-x,v-y);dx=(v-y)*k;dy=(x-u)*k
 return plate([(x+dx,y+dy),(u+dx,v+dy),(u-dx,v-dy),(x-dx,y-dy)],h)
def eye(r,y,w):
 return Part.makeCylinder(r,w,V(PIN[0],y,PIN[1]),V(0,1,0))
def frame(s):
 s.translate(V(0,MID,0));s.rotate(V(),V(0,0,1),ANGLE);return s

CHEEKS=[
 [(-31,0),(27,0),(27,6),(-15,55),(-36,40)],
 [(-30,0),(-9,0),(-9,44),(-34,45)],
 [(-18,0),(25,0),(25,12),(-10,46),(-35,40)],
 [(-31,0),(9,0),(9,26),(-16,53),(-36,40)],
 [(-32,0),(28,0),(28,5),(3,15),(-11,44),(-36,40)],
 [(-23,0),(16,0),(2,30),(-18,54),(-36,40)],
 [(-31,0),(22,0),(22,14),(-3,22),(-12,46),(-37,41)],
 [(-29,0),(4,0),(-10,30),(-9,46),(-36,40)]]
