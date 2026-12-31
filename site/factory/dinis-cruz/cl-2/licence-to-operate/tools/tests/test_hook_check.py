# The compaction hook check of tools/issue.py on made-up repositories (LTO_CHECK_ONLY: nothing is written or issued).
# Run from the repository root; LTO_SCRATCH holds clones of Site__Agent__Maestro and Site__Agent__Infra (the two real hooks).
import json,os,subprocess,sys,tempfile
tool=os.path.abspath('site/factory/dinis-cruz/cl-2/licence-to-operate/tools/issue.py'); L=os.environ.get('LTO_SCRATCH','/tmp/lto')
def read(repo,path): return subprocess.check_output(['git','-C',f'{L}/src-{repo}','show',f'origin/dev:{path}'])
HOOKS={'first':read('Site__Agent__Maestro','tools/after-compact.sh'),'own':read('Site__Agent__Infra','site/factory/dinis-cruz/cl-2/drafts/after-compact/after-compact.sh')}
ME='session_'+'M'*24; OTHER='session_'+'O'*24
def git(d,*a): subprocess.run(['git','-C',d,'-c','user.name=t','-c','user.email=t@example.invalid','-c','commit.gpgsign=false',*a],check=True,capture_output=True)
def setup(session,parent=None):
    d={"session":f"https://claude.ai/code/{session}"}
    if parent: d["parent"]={"session":f"https://claude.ai/code/{parent}"}
    return json.dumps(d,indent=1)
def run(name,want_ok,kind,areas):
    t=tempfile.mkdtemp(); o=f'{t}/origin'; os.makedirs(o); git(o,'init','-q','-b','dev')
    files={'.claude/settings.json':json.dumps({"hooks":{"SessionStart":[{"matcher":"compact","hooks":[{"type":"command","command":"$CLAUDE_PROJECT_DIR/tools/after-compact.sh"}]}]}}),
           'tools/after-compact.sh':HOOKS[kind],'site/keys/qqzzv.json':json.dumps({"agent":"qqzzv@test","session":ME,"signing_fingerprint":"sha256:0"})}
    for a,body in areas.items(): files[f'site/factory/{a}/setup.json']=body
    for p,b in files.items():
        os.makedirs(os.path.dirname(f'{o}/{p}'),exist_ok=True); open(f'{o}/{p}','wb').write(b if isinstance(b,bytes) else b.encode())
    git(o,'add','-A'); git(o,'commit','-q','-m','x')
    subprocess.run(['git','clone','-q',o,f'{t}/src-Fake'],check=True,capture_output=True)
    r=subprocess.run([sys.executable,'-O',tool,'x','gen1','qqzzv@test',ME,'x','x','made/Fake','site/keys/qqzzv.json','origin/dev'],env=dict(os.environ,LTO_SCRATCH=t,LTO_CHECK_ONLY='1'),capture_output=True,text=True)
    ok=(r.returncode==0)==want_ok and (want_ok or 'area not mapped' in r.stderr)
    print('ok  ' if ok else 'FAIL',name); return ok
res=[]
for kind in ('first','own'):
    res.append(run(f'{kind}: own area, and named as a parent elsewhere: passes',True,kind,{'p/me':setup(ME),'p/c/child':setup(OTHER,ME)}))
    res.append(run(f'{kind}: the session is nobody\'s own: refused',False,kind,{'p/child':setup(OTHER,ME)}))
res.append(run('first: a neighbour that only names the session comes before the own area: refused',False,'first',{'p/c/a-child':setup(OTHER,ME),'p/c/me':setup(ME)}))
res.append(run('own: the same neighbour, the repaired hook loads the own area: passes',True,'own',{'p/c/a-child':setup(OTHER,ME),'p/c/me':setup(ME)}))
res.append(run('own: two areas claim the session as their own: refused',False,'own',{'p/me':setup(ME),'p/me2':setup(ME)}))
print(sum(res),'of',len(res)); sys.exit(0 if all(res) else 1)
