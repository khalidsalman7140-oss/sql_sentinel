from pathlib import Path
import zipfile, re, hashlib, zlib
R=Path(__file__).resolve().parents[1]; O=R/'dist'; O.mkdir(exist_ok=True)
blocked={'.git','.venv','.pytest_cache','__pycache__','runtime','dist'}
items={}
for p in sorted(R.rglob('*')):
 k=p.relative_to(R).as_posix()
 if not p.is_file() or set(p.relative_to(R).parts)&blocked or p.suffix in ('.key','.pem','.db','.pyc') or p.name.startswith('.env') and p.name!='.env.example':continue
 items[k]=p.read_bytes()
full={'sql_sentinel/'+k:v for k,v in items.items()}
central={'engine.py','sqli_ml.py','input_formats.py','requirements.txt','start.sh','render.yaml','.python-version','.gitignore','LICENSE','THIRD_PARTY_NOTICES.md','deploy/secrets.env.example','artifacts/model.joblib','artifacts/metadata.json'}
agent={'engine.py','sqli_ml.py','requirements.txt','requirements-agent.txt','LICENSE','THIRD_PARTY_NOTICES.md','artifacts/model.joblib','artifacts/metadata.json','monitor/__init__.py','monitor/agent.py','monitor/common.py'}
def ship(name,data):
 p=O/name
 with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as z:
  for k,v in data.items():z.writestr(k,v)
 with zipfile.ZipFile(p) as z:assert z.testzip() is None
 print(name,p.stat().st_size);return p
paths=[ship('SQL_Sentinel.zip',full),ship('Sentinel_Render.zip',{k:v for k,v in items.items() if k in central or k.startswith(('monitor/','docs/','licenses/')) and not k.endswith(('.pdf','.docx'))}),ship('Sentinel_Linux_Agent.zip',{'sql_sentinel/'+k:v for k,v in items.items() if k in agent or k.startswith(('deploy/','licenses/')) or k=='docs/QUICKSTART_AR.md'})]
parts=[]; one={}; size=0
for k,v in full.items():
 n=len(zlib.compress(v))+2*len(k)+200
 if size+n>3_650_000 and one:parts.append(one);one={};size=0
 one[k]=v;size+=n
if one:parts.append(one)
restored={}
for i,part in enumerate(parts,1):
 p=ship(f'Sentinel_Phone_{i:02}_of_{len(parts):02}.zip',part);paths.append(p);assert p.stat().st_size<4_000_000
 with zipfile.ZipFile(p) as z:restored.update((k,z.read(k)) for k in z.namelist())
assert full==restored
(O/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in paths))
