import os,sys,json,time
from pathlib import Path
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[3]
sys.path.insert(0,str(ROOT/'backend'))
from dotenv import load_dotenv
load_dotenv(ROOT/'.env')
os.environ.update(AWS_PROFILE='682914319924_WmReadOnlyPermissionSet',AWS_CONFIG_FILE='C:/Users/manur/.aws/config',AWS_SHARED_CREDENTIALS_FILE='C:/Users/manur/.aws/credentials',AWS_EC2_METADATA_DISABLED='true',AWS_DEFAULT_REGION='ap-south-1')
from app.mcp_server import server as s
cases=[('ppt_polycab',{'source':'ppt','ticker':'POLYCAB','quarter':'Q4','fy':'FY26'}),('ppt_tatapower',{'source':'ppt','ticker':'TATAPOWER','quarter':'Q4','fy':'FY26'}),('ppt_waareertl',{'source':'ppt','ticker':'WAAREERTL','quarter':'Q4','fy':'FY26'}),('concall_polycab',{'source':'concall','ticker':'POLYCAB','quarter':'Q1','fy':'FY27','facets':['summary','evidence','wtt']}),('broker_polycab',{'source':'broker','ticker':'POLYCAB','quarter':'Q4','fy':'FY26','include_document':True}),('missing_dlf_ppt',{'source':'ppt','ticker':'DLF','quarter':'Q1','fy':'FY27'})]
records=[]
for name,args in cases:
 start=time.monotonic();d=json.loads(s.get_source_data(**args));rec={'name':name,'arguments':args,'result':d,'elapsed_seconds':round(time.monotonic()-start,3)}
 (OUT/f'live_{name}.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(name,d.get('status'),'complete',d.get('source_complete'),flush=True);records.append({'name':name,'status':d.get('status'),'source_complete':d.get('source_complete'),'source_keys':d.get('source_keys',[])})
(OUT/'live_source_summary.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
