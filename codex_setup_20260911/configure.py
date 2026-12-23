"""Add only FinLens MCP settings and its existing token to the user's Codex setup."""
import datetime,json,os,tomllib,winreg,ctypes
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
CONFIG=Path('C:/Users/manur/.codex/config.toml')
entry=json.loads((ROOT/'.mcp.json').read_text(encoding='utf-8'))['mcpServers']['ConcallSearch']
assert entry['url']=='https://wm-ai-api.util.smallcase.com/mcp/'
token=entry['headers']['x-mcp-key'];assert token and '${' not in token
old_bytes=CONFIG.read_bytes() if CONFIG.exists() else b''
old_text=old_bytes.decode('utf-8-sig');old=tomllib.loads(old_text)
expected={'url':entry['url'],'env_http_headers':{'x-mcp-key':'FINLENS_MCP_KEY'},'startup_timeout_sec':30,'tool_timeout_sec':120}
existing=old.get('mcp_servers',{}).get('finlens')
if existing is not None and existing!=expected:raise RuntimeError('Existing FinLens configuration differs; inspect before changing it.')
if existing is None:
    addition='\n\n[mcp_servers.finlens]\nurl = "https://wm-ai-api.util.smallcase.com/mcp/"\nenv_http_headers = { "x-mcp-key" = "FINLENS_MCP_KEY" }\nstartup_timeout_sec = 30\ntool_timeout_sec = 120\n'
    updated=old_text.rstrip()+addition
    parsed=tomllib.loads(updated)
    assert parsed['mcp_servers'].pop('finlens')==expected
    if 'mcp_servers' not in old and not parsed['mcp_servers']:del parsed['mcp_servers']
    assert parsed==old,'Unrelated settings changed'
    stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    backup=CONFIG.with_name(CONFIG.name+'.before-finlens-'+stamp+'.bak')
    with backup.open('xb') as f:f.write(old_bytes)
    CONFIG.write_text(updated,encoding='utf-8')
    print('Updated Codex configuration; preserved existing settings; backup:',backup.name)
else:print('FinLens configuration already matches')
with winreg.CreateKey(winreg.HKEY_CURRENT_USER,'Environment') as key:
    winreg.SetValueEx(key,'FINLENS_MCP_KEY',0,winreg.REG_SZ,token)
os.environ['FINLENS_MCP_KEY']=token
# Notify Windows of the updated user environment. Running applications still need restart.
try:
    result=ctypes.c_size_t()
    notify=ctypes.windll.user32.SendMessageTimeoutW
    notify.argtypes=[ctypes.c_void_p,ctypes.c_uint,ctypes.c_size_t,ctypes.c_wchar_p,ctypes.c_uint,ctypes.c_uint,ctypes.POINTER(ctypes.c_size_t)]
    notify.restype=ctypes.c_size_t
    notify(0xffff,0x001a,0,'Environment',0x0002,5000,ctypes.byref(result))
except Exception:pass
print('FINLENS_MCP_KEY saved to user environment; value not displayed')
# Persist a non-secret verification record only.
record={'config_path':str(CONFIG),'server':'finlens','url':entry['url'],'token_saved_to_user_environment':True,'unrelated_config_preserved':True}
(Path(__file__).parent/'configuration_result.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
