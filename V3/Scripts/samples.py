from fields import *
from PIL import Image,ImageDraw,ImageFont
os.chdir(ROOT)
sheet=Image.new('RGB',(1750,1452),'white')
pen=ImageDraw.Draw(sheet)
font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',18)
rows=[dict(id=r['id'],path=r['stl'],source='V2') for r in csv.DictReader(open('manifest.csv')) if int(r['id'][-3:]) in (1,3,12,40,95)]
ren=vtk.vtkRenderer();ren.SetBackground(.95,.966,.98)
win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.AddRenderer(ren);win.SetSize(704,432);win.SetMultiSamples(0)
mapper=vtk.vtkPolyDataMapper();act=vtk.vtkActor();act.SetMapper(mapper);ren.AddActor(act)
cam=ren.GetActiveCamera();cam.SetFocalPoint(10,-74,20);cam.ParallelProjectionOn()

for i,r in enumerate(rows):
 rd=read(Path(r['path']))
 norm=vtk.vtkPolyDataNormals();norm.SetInputConnection(rd.GetOutputPort());norm.ConsistencyOn();norm.AutoOrientNormalsOn();norm.SetFeatureAngle(37)
 mapper.SetInputConnection(norm.GetOutputPort());mapper.ScalarVisibilityOff()
 act.GetProperty().SetColor(*{'Original':(.3,.53,.82),'V1':(.86,.5,.2),'V2':(.28,.56,.73)}[r['source']])
 act.GetProperty().SetAmbient(.18)
 for view,pos,up,scale in [('iso',(-210,-190,240),(0,0,1),84),('plan',(10,-74,350),(-1,0,0),72)]:
  dest=Path('assets/parts')/(r['id']+'_'+view+'.webp')
  if view=='plan':continue
  cam.SetPosition(*pos);cam.SetViewUp(*up);cam.SetParallelScale(scale);ren.ResetCameraClippingRange();win.Render()
  cap=vtk.vtkWindowToImageFilter();cap.SetInput(win);cap.ReadFrontBufferOff();cap.Update()
  rgb=vtk_to_numpy(cap.GetOutput().GetPointData().GetScalars()).reshape(432,704,3)
  x=6+i%5*350;y=4+i//5*242
  sheet.paste(Image.fromarray(rgb[::-1]).resize((338,208)),(x,y))
  pen.text((x+6,y+211),r['id'],font=font,fill='#183d56')
 if i%50==0:print(i,flush=True)

sheet.save('review/Samples.png')
