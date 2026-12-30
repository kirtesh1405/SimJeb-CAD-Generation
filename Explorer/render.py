from build import *
ren=vtk.vtkRenderer();ren.SetBackground(.95,.966,.98)
win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.AddRenderer(ren);win.SetSize(640,460);win.SetMultiSamples(0)
mapper=vtk.vtkPolyDataMapper();act=vtk.vtkActor();act.SetMapper(mapper);ren.AddActor(act)
cam=ren.GetActiveCamera();cam.SetFocalPoint(10,-74,20);cam.ParallelProjectionOn()
Path('assets/parts').mkdir(parents=True,exist_ok=True)
for i,r in enumerate(rows):
 rd=read(Path(r['path']))
 norm=vtk.vtkPolyDataNormals();norm.SetInputConnection(rd.GetOutputPort());norm.ConsistencyOn();norm.AutoOrientNormalsOn();norm.SetFeatureAngle(37)
 mapper.SetInputConnection(norm.GetOutputPort());mapper.ScalarVisibilityOff()
 act.GetProperty().SetColor(*{'Original':(.3,.53,.82),'V1':(.86,.5,.2),'V2':(.1,.65,.57)}[r['source']])
 act.GetProperty().SetAmbient(.18)
 for view,pos,up,scale in [('iso',(-210,98,226),(0,0,1),84),('plan',(10,-74,350),(-1,0,0),72)]:
  dest=Path('assets/parts')/(r['id']+'_'+view+'.webp')
  if dest.exists():continue
  cam.SetPosition(*pos);cam.SetViewUp(*up);cam.SetParallelScale(scale);ren.ResetCameraClippingRange();win.Render()
  cap=vtk.vtkWindowToImageFilter();cap.SetInput(win);cap.ReadFrontBufferOff();cap.Update()
  rgb=vtk_to_numpy(cap.GetOutput().GetPointData().GetScalars()).reshape(460,640,3)
  Image.fromarray(rgb[::-1]).save(dest,quality=90)
 if i%50==0:print(i,flush=True)
