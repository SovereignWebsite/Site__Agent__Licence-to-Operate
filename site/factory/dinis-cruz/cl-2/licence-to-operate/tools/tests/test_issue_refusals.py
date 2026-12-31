# Each refusal of tools/issue.py, under python -O, in a throwaway copy: the tool must exit non-zero and change no file.
# Run from the repository root; LTO_SCRATCH holds clones of the key repositories (cl-2.rm.conductor's, IaC, Security).
import json,os,shutil,subprocess,sys,tempfile,hashlib
A='site/factory/dinis-cruz/cl-2/licence-to-operate'; a='cl-2.rm.conductor'; F=f'{A}/licences/{a}/gen1'
lic=json.load(open(f'{F}/licence.json')); k=lic['agent_key']; draft=f'{A}/drafts/{a}/gen1/licence.draft.json'
sha=hashlib.sha256(open(draft,'rb').read()).hexdigest(); ES='session_'+'A'*24; EI='12345678-1234-1234-1234-123456789abc'
ev={"session":ES,"event_id":EI,"role":"user","client_platform":"test","text_sha256":"a"*64,"read_at":"2000-01-01T00:00Z"}
def tree(t): return {os.path.relpath(os.path.join(r,n),t):hashlib.sha256(open(os.path.join(r,n),'rb').read()).hexdigest() for r,_,fs in os.walk(t) for n in fs}
def edit_review(t,keep_manifest):
    p=f'{t}/{F}/reviews/abp.json'; d=json.load(open(p)); d.update({'changed':1} if keep_manifest else {'result':'fail','generations':{},'result_after_follow_up':None}); b=json.dumps(d).encode(); open(p,'wb').write(b)
    if not keep_manifest:
        m=json.load(open(f'{t}/{F}/manifest.json')); [x.update(sha256=hashlib.sha256(b).hexdigest()) for x in m['files'] if x['path']=='reviews/abp.json']; json.dump(m,open(f'{t}/{F}/manifest.json','w'))
def run(name,want,env={},rec=ev,hook=None,args=None):
    t=tempfile.mkdtemp(); shutil.copytree(A,f'{t}/{A}',ignore=shutil.ignore_patterns('r1.json'))
    rp=tempfile.mktemp(); json.dump({"events":[rec]},open(rp,'w'))
    e=dict(os.environ,LTO_DRAFT=draft,LTO_DRAFT_SHA=sha,LTO_R1=f'{ES} {EI}',LTO_R1_RECORD=rp); e.update(env); e={x:y for x,y in e.items() if y is not None}
    if hook: hook(t)
    before=tree(t)
    argv=args or [a,'gen1',a+'@dinis',lic['session'].rsplit('/',1)[-1],'x','2000-01-01T00:00Z',k['repository'],k['file'],k['commit']]
    r=subprocess.run([sys.executable,'-O',os.path.abspath(f'{A}/tools/issue.py'),*argv],cwd=t,env=e,capture_output=True,text=True)
    said=(r.stdout+r.stderr).strip().splitlines()[-1][:110]
    ok=(r.returncode==0 and want is None) or (r.returncode!=0 and want is not None and want in r.stderr and tree(t)==before)
    print('ok  ' if ok else 'FAIL',name,'|',said); shutil.rmtree(t); return ok
I=json.load(open(f'{A}/licences/cl-2.infra/gen2/licence.json')); ik=I['agent_key']
res=[run('control: a complete run issues',None),
 run('R1 record not set','LTO_R1_RECORD is not set',{'LTO_R1_RECORD':None}),
 run('R1 sentence not set','LTO_R1 is not set',{'LTO_R1':None}),
 run('no draft','LTO_DRAFT is not set',{'LTO_DRAFT':None}),
 run('other draft text','not the reviewed text',{'LTO_DRAFT_SHA':'0'*64}),
 run('event id of zeros','full event id',rec=dict(ev,event_id='00000000-0000-0000-0000-000000000000')),
 run('not a user turn','not a user turn',rec=dict(ev,role='assistant')),
 run('no client_platform','client_platform',rec=dict(ev,client_platform=None)),
 run('no text hash','sha256 of the text',rec=dict(ev,text_sha256='')),
 run('sentence lacks the event','LTO_R1 must name',{'LTO_R1':ES}),
 run('a review that fails','not four passes',hook=lambda t:edit_review(t,False)),
 run('review changed after publishing','not the file in the manifest',hook=lambda t:edit_review(t,True)),
 run('no key entry','key entry',{'LTO_KEY_ENTRY':'nobody'},args=['cl-2.infra','gen2','cl-2.infra@dinis',I['session'].rsplit('/',1)[-1],'x','2000-01-01T00:00Z',ik['repository'],ik['file'],ik['commit']])]
print(sum(res),'of',len(res)); sys.exit(0 if all(res) else 1)
