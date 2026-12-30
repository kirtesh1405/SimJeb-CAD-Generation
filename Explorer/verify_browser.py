from app import app
from werkzeug.serving import make_server
import threading,subprocess,tempfile,os,time
from pathlib import Path
server=make_server('127.0.0.1',0,app.server,threaded=True)
threading.Thread(target=server.serve_forever,daemon=True).start()
shot=Path('../V3/review/Dash_V3.png').resolve()
before=shot.stat().st_mtime if shot.exists() else 0
profile=Path(tempfile.mkdtemp())
print(server.server_port,flush=True)
subprocess.Popen([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe','--headless=new','--disable-background-networking','--no-first-run','--user-data-dir='+str(profile),'--enable-unsafe-swiftshader','--window-size=1540,1100','--virtual-time-budget=12000','--screenshot='+str(shot),f'http://127.0.0.1:{server.server_port}/'])
for t in range(60):
 time.sleep(.5)
 if shot.exists() and shot.stat().st_mtime>before:break
server.shutdown()
