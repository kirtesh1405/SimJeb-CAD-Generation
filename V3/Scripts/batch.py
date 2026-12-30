import os,sys,subprocess
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',TBB_NUM_THREADS='1')
n=int(sys.argv[1])
ps=[subprocess.Popen([sys.executable,'Scripts/generate.py',str(i),str(n)],stdout=open(f'logs/batch{i}.log','w'),stderr=subprocess.STDOUT) for i in range(n)]
print([p.wait() for p in ps])
