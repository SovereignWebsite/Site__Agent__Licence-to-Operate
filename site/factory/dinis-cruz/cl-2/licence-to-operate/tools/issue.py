# Issue a licence once all four reviews in the folder pass: writes evidence/security-environment.json,
# decision.json, licence.json, updates manifest.json and ledger.json. Run from the repository root; commit signed.
# usage: issue.py <agent folder> <genN> <agent id> <session id> <parent text> <time> <key repo owner/name> <key path> <key commit>
# If the ABP review carries `denials` (at most 12 {area, ids, pattern, state}), they are checked and copied unchanged into the licence with denials_source.
# The licence names the agent's own key (agent_key: repository, file, full publishing commit, signing_fingerprint), so a checker can
# require the key it verifies to be the one licensed; a key swap needs a new licence (cl-2.aws.iam gen 2 and cl-2.security gen 4, 7 Dec 2026 ~23:06 UTC).
import json,hashlib,subprocess,os,sys
def need(ok,msg):  # explicit: an assert vanishes under python -O and PYTHONOPTIMIZE
    if not ok: sys.exit(f'refused: {msg}')
# Every check runs before the first write into the licence folder or the ledger.
a,gen,aid,sess,parent,T,krepo,kpath,kcommit=sys.argv[1:10]; g=int(gen[3:])
K=os.environ.get('LTO_SCRATCH','/tmp/lto')+'/src-'+krepo.split('/')[1]
if not os.path.isdir(K): subprocess.run(['git','clone','-q','--depth','200','-b','dev',f'https://github.com/{krepo}',K],check=True)
subprocess.run(['git','-C',K,'fetch','-q','origin','dev'])
import re
if not re.fullmatch(r'session_[A-Za-z0-9]{20,}',sess): sys.exit(f'bad session id: {sess!r}')
kfull=subprocess.check_output(['git','-C',K,'rev-parse',kcommit+'^{commit}']).decode().strip()
if not re.fullmatch(r'[0-9a-f]{40}',kfull): sys.exit(f'key commit not a full sha: {kfull!r}')
kj=json.loads(subprocess.check_output(['git','-C',K,'show',f'{kfull}:{kpath}']))
if os.environ.get('LTO_KEY_ENTRY'):  # a key listed in a shared keys file (the IaC team/keys.json): take that agent's one entry
    hit=[x for x in kj['keys'] if x.get('agent')==os.environ['LTO_KEY_ENTRY'] and x.get('status')=='active']
    need(len(hit)==1,'key entry: exactly one active entry for this agent'); kj=hit[0]
if kj.get('session','').rsplit('/',1)[-1]!=sess: sys.exit(f"key file names another session: {kj.get('session')!r}")
if kj.get('agent')!=aid: sys.exit(f"key file names another agent: {kj.get('agent')!r} (expected {aid!r})")
# Compaction hook (Dinis Cruz, ~00:56 UTC 8 Dec 2026, in cl-2.aws.dev's session: "add the hook and let the ABP , JMP and LtO that this hook
# is now one of the checks and capabilities that needs to happen for all new sessions"): the agent's home repository, at dev head, runs a
# SessionStart hook whose matcher covers "compact", and the script it calls names this agent (its key file or key label), so its area is mapped.
hc=subprocess.check_output(['git','-C',K,'rev-parse','origin/dev']).decode().strip()
try: st=json.loads(subprocess.check_output(['git','-C',K,'show',f'{hc}:.claude/settings.json'],stderr=subprocess.DEVNULL))
except Exception: sys.exit(f'compact hook: {krepo} has no .claude/settings.json at dev {hc[:7]}')
cmds=[h.get('command','') for e in st.get('hooks',{}).get('SessionStart',[]) if 'compact' in str(e.get('matcher','')) for h in e.get('hooks',[])]
if not cmds: sys.exit(f'compact hook: {krepo} .claude/settings.json has no SessionStart hook matching "compact"')
scripts=sorted({m for c in cmds for m in re.findall(r'(?:\$CLAUDE_PROJECT_DIR/|\./)?((?:tools|\.claude)/[\w./-]+\.(?:sh|mjs|js|py))',c)})
names={kpath.rsplit('/',1)[-1][:-5],str(kj.get('bundle',{}).get('label','')),aid.split('@')[0]}-{''}
mapped=[]
for s_ in scripts:
    try: body=subprocess.check_output(['git','-C',K,'show',f'{hc}:{s_}'],stderr=subprocess.DEVNULL).decode('utf-8','replace')
    except Exception: continue
    if any(n.split('-sovereignwebsite')[0] in body for n in names): mapped.append(s_)
    # Content, not only presence (cl-2.abp gen 4, 01:19 UTC 8 Dec; cl-2.security gen 6 150db03): the hook prints paths and public
    # fingerprints only, so it must never open the private key folders.
    bad=[p for p in ('.sw-secret','.sg-send','signing_private','private.pem') if p in body]
    # Paths only: no printing of state-file text (cl-2.abp gen 4, 4b2fc08, 01:27 UTC 8 Dec).
    bad+=[m.group(0)[:60] for m in re.finditer(r'\b(?:cat|head|tail|sed|awk|less|more|open\()[^\n]*\b(?:restart|now)\.md',body)]
    if bad: sys.exit(f'compact hook: {s_} in {krepo} at {hc[:7]} opens private key material or prints state-file text ({"; ".join(bad)}); paths and public fingerprints only')
# A hook kept by infra names no agent: it finds the area from the public setup.json files. That counts as mapped only if the script
# is byte for byte one that has been read (its SHA-256 below; a changed hook needs a reading and a new line here) AND the area that
# this very script would load for this session is the agent's own (its setup.json has this session as its top-level "session").
# 'first': the older script takes the first setup.json that mentions the session, two folders below site/factory before three;
# to be independent of how a shell sorts, the first group that mentions it must hold exactly one file, the agent's own.
# 'own': the repaired scripts take the one setup.json whose own session this is; none or several load nothing.
READ_HOOKS={'29838d010e9233a970fc594d23fff799bcbfb6d81a2dec2200830d0f9204506e':'first'}  # Infra, Conductor, Maestro tools/after-compact.sh, 31 Dec 2026
READ_HOOKS['42c496ef4242e51d6f2a0b6333edbd7881dd7b1f71be4a7f3d11cbc24b789719']='own'  # the repair; read by account C, ten of ten
READ_HOOKS['f0541d64603bdf61520cc1a8ea7c18dc44400db5154e9ef6f2f15d08f6bbf857']='own'  # Programme-Manager's repair (Infra fbc8764); account C T-109.1
READ_HOOKS['dd8c736dffb3f8da1a7681a1579ac736fc39f81a456cf25870e146f1157ffb86']='first'  # Site__Agent__Dev tools/after-compact.sh, same selection; account C T-103
def shown(f): return subprocess.run(['git','-C',K,'show',f'{hc}:{f}'],capture_output=True).stdout
def own(f):
    try: v=json.loads(shown(f)).get('session')
    except Exception: return False
    return isinstance(v,str) and v.rstrip('/').split('/')[-1]==sess
if not mapped:
    files=[f for f in subprocess.check_output(['git','-C',K,'ls-tree','-r','--name-only',hc,'--','site/factory']).decode().split('\n') if f.endswith('/setup.json')]
    for s_ in scripts:
        kind=READ_HOOKS.get(hashlib.sha256(shown(s_)).hexdigest())
        if kind=='first':
            for depth in (5,6):
                hit=[f for f in files if len(f.split('/'))==depth and sess.encode() in shown(f)]
                if hit: break
            if len(hit)==1 and own(hit[0]): mapped.append(s_)
        elif kind=='own':
            if len([f for f in files if len(f.split('/'))<=7 and own(f)])==1: mapped.append(s_)
if not mapped: sys.exit(f'compact hook: none of {scripts} in {krepo} at {hc[:7]} names {sorted(names)} (area not mapped)')
compact_hook={"repository":krepo,"commit":hc,"settings":".claude/settings.json","scripts":mapped,"matcher":"compact"}
if os.environ.get('LTO_CHECK_ONLY'): print('compact hook ok', compact_hook); sys.exit(0)
agent_key={"repository":krepo,"file":kpath,"commit":kfull,"signing_fingerprint":kj['signing_fingerprint'],"encryption_fingerprint":kj.get('fingerprint')}
S=os.environ.get('LTO_SCRATCH','/tmp/lto')+'/src-Site__Agent__Security'
if not os.path.isdir(S): subprocess.run(['git','clone','-q','--depth','50','-b','dev','https://github.com/SovereignWebsite/Site__Agent__Security',S],check=True)
subprocess.run(['git','-C',S,'fetch','-q','origin','dev'])
envc=subprocess.check_output(['git','-C',S,'log','-1','--format=%H','origin/dev','--','site/factory/dinis-cruz/cl-2/security/licence/environment.json']).decode().strip()
env=subprocess.check_output(['git','-C',S,'show',f'{envc}:site/factory/dinis-cruz/cl-2/security/licence/environment.json'])
D='site/factory/dinis-cruz/cl-2/licence-to-operate'
me='cl-2.licence-to-operate@dinis (gen 16, key site/keys/cl-2.licence-to-operate.json 67db96f, signing sha256:8ed81f10dae0f415)'
out=f'{D}/licences/{a}/{gen}'; m=json.load(open(out+'/manifest.json'))
# ABP R13 (Site__Agent__ABP 2c625db, 8 Dec 2026): at most 500 KB per file in Git; a larger file in the folder stops the issue (vault it, R12).
big=[f'{r}/{n}' for r,_,fs in os.walk(out) for n in fs if os.path.getsize(f'{r}/{n}')>500*1024]
if big: sys.exit(f'R13: files over 500 KB in {out}: {big}')
revs={}
for r in ["jml","abp","security","accountant"]:
    f=[x for x in m['files'] if x['path']==f'reviews/{r}.json'][0]; d=json.load(open(f'{out}/reviews/{r}.json'))
    revs[r]={"file":f'reviews/{r}.json',"sha256":f['sha256'],"source_commit":f['source_commit'],"result":(d.get('generations',{}).get(gen,{}).get('result') if d.get('generations',{}).get(gen) else None) or d.get('result_after_follow_up') or d.get('result')}  # a per-generation result wins over the top-level one (gen 3, 7 Dec)
for r,v in revs.items():  # keep both steps when a review passed only after a follow-up (cl-2.security gen 5, L3)
    d=json.load(open(f'{out}/reviews/{r}.json')); rg=d.get('generations',{}).get(gen) or {}
    first=str(rg.get('result') or d.get('result') or ''); fu=rg.get('result_after_follow_up') or d.get('result_after_follow_up')
    v['shown']=f"conditions, then {fu}" if (fu and 'condition' in first.lower()) else ('conditions, then pass' if v['result']=='pass after follow-up' else v['result'])
PASS={'pass','pass after follow-up'}  # the second literal: cl-2.security gen 5's form (8 Dec), same meaning as result_after_follow_up=pass
import re  # cl-2.accountant gen 7's re-check form, e.g. 'pass (conditions met a1f72f5)' (gen 11 issuer, 8 Dec)
need(all(v['result'] in PASS or re.fullmatch(r'pass[ ,]+\(?conditions? met [0-9a-f]{7,40}(?:, [0-9a-f]{7,40})*\)?',str(v['result'])) for v in revs.values()),f'not four passes: { {r:v["result"] for r,v in revs.items()} }')
for r,v in revs.items(): need(hashlib.sha256(open(f'{out}/{v["file"]}','rb').read()).hexdigest()==v['sha256'],f'review {r} is not the file in the manifest')
# ABP denials (Dinis ~00:30 UTC 8 Dec, via b.maestro gen 12; shape by cl-2.abp gen 3, Site__Agent__ABP c0669ed, agreed by gen 5):
# what the agent can reach but must not use, grouped by area, copied unchanged from the ABP review; never edited here.
ab=json.load(open(f'{out}/reviews/abp.json')); den=(ab.get('generations',{}).get(gen) or {}).get('denials',ab.get('denials'))
if den is not None:
    if not isinstance(den,list) or not 1<=len(den)<=12: sys.exit(f'denials: 1 to 12 entries expected, got {den!r:.200}')
    for d in den:
        if set(d)-{'area','ids','pattern','state'} or not all(isinstance(d.get(k),str) and d[k] for k in ('area','pattern','state')): sys.exit(f'denials entry fields: {d!r}')
        if d['state'] not in ('blocked','logged','rule'): sys.exit(f"denials state {d['state']!r}: blocked, logged or rule")
        if len(d['pattern'])>80: sys.exit(f"denials pattern over 80 characters: {d['pattern']!r}")
        if not isinstance(d.get('ids'),list) or not d['ids'] or not all(isinstance(i,str) and re.fullmatch(r'[A-Za-z0-9_.-]+(:[A-Za-z0-9_./-]+)?',i) for i in d['ids']): sys.exit(f"denials ids: {d.get('ids')!r}")
dec={"agent":aid,"generation":g,"session":f"https://claude.ai/code/{sess}","decision":"issue","decided_by":me,"decided_at":T,"reviews":revs,
     "standing_notes":["Security: account B environment least access (evidence/security-environment.json), the maestro's and Dinis's, not the agent's"],
     "basis":"all four reviewers signed pass"}
lic={"agent":aid,"session":f"https://claude.ai/code/{sess}","generation":g,"account":"cl-2 (account B)","parent":parent,
     "agent_key":agent_key,"compact_hook":compact_hook,"issued_by":me,"issued_at":T,"valid_until":f"end of this session (gen {g})","state":"issued","result":"licensed",
     "reviews":{r:f"{v['source_commit'][:7]} ({v['shown']})" for r,v in revs.items()},
     "conditions":["Standing environment note (Security): no new credentials on account B's shared environment until b.maestro and Dinis narrow it; its setup.json declares the environment credentials it does not use.",
                   "Yes-gates in role.md hold: no outreach, paid run, new repository, new session beyond its mandate, or publishing beyond its own repositories without Dinis's yes in its own session; a quote first for anything paid.",
                   "Standing condition 8.1: no private repositories.",
                   "Recycle at its point, with a hand-over; the next generation gets a new licence."],
     "check":"A checker requires the key it verifies to have agent_key.signing_fingerprint. Before a critical action, read site/factory/dinis-cruz/cl-2/licence-to-operate/ledger.json at dev head; act only if this licence is 'issued' and halt is null.",
     "how_to_show":"Copy this licence.json into your own repository (your area, licence/licence.json), commit signed and push; send cl-2.licence-to-operate the link (your GitHub Pages site if it has one, else GitHub at the commit) so it can check the copy matches; then render it with Site__Agent__Licence-to-Operate tools/lto-render.py <licence.json> licence.svg --png licence.png --link <your link> and show licence.png in your session (SendUserFile); post Licence: <link> in your chat and now.md; 🪪 may go in your title (Dinis Cruz, 7 Dec 2026 ~14:58 UTC)."}
if den is not None:
    lic['denials']=den
    lic['denials_source']={"review":"reviews/abp.json","sha256":revs['abp']['sha256'],"repository":"SovereignWebsite/Site__Agent__ABP","commit":revs['abp']['source_commit']}
# Every licence is a reviewed draft's exact text, and rests on Dinis's words. LTO_DRAFT (path), LTO_DRAFT_SHA (its sha256, as
# reviewed), LTO_R1 (the sentence), LTO_R1_RECORD (path). The tool cannot know what an event says: the issuer reads each one at its
# source with get_event and writes the record {"events":[{session, event_id, role, client_platform, text_sha256, read_at}]},
# which is kept beside the licence as evidence/r1.json.
for v in ('LTO_DRAFT','LTO_DRAFT_SHA','LTO_R1','LTO_R1_RECORD'): need(os.environ.get(v),f'{v} is not set')
raw=open(os.environ['LTO_DRAFT'],'rb').read()
need(hashlib.sha256(raw).hexdigest()==os.environ['LTO_DRAFT_SHA'],'draft is not the reviewed text')
dr=json.loads(raw); need(dr.get('agent')==aid and str(dr.get('session','')).endswith(sess) and dr.get('generation')==g,'draft is for another agent, session or generation')
for x in ('parent','lane','scope','conditions','valid_until','grant','grant_dev'):
    if x in dr: lic[x]=dr[x]
r1=os.environ['LTO_R1']; rec_raw=open(os.environ['LTO_R1_RECORD'],'rb').read(); ev=json.loads(rec_raw).get('events')
need(isinstance(ev,list) and ev,'R1 record: no events')
for e in ev:
    es,ei=str(e.get('session','')),str(e.get('event_id',''))
    need(re.fullmatch(r'session_[A-Za-z0-9]{20,}',es),'R1 record: session id')
    need(re.fullmatch(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}',ei) and set(ei)-set('0-'),'R1 record: full event id')
    need(e.get('role')=='user','R1 record: the event is not a user turn')
    need(e.get('client_platform'),'R1 record: no client_platform (a typed turn names the app it came from)')
    need(re.fullmatch(r'[0-9a-f]{64}',str(e.get('text_sha256',''))),'R1 record: sha256 of the text')
    need(re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d)?Z',str(e.get('read_at',''))),'R1 record: read_at')
    need(es in r1 and ei in r1,'LTO_R1 must name the session and the full event id of each recorded event')
lic['r1']=r1; lic['r1_record']={"path":"evidence/r1.json","sha256":hashlib.sha256(rec_raw).hexdigest()}
lic['draft']={"path":os.environ['LTO_DRAFT'],"sha256":os.environ['LTO_DRAFT_SHA']}
dec['r1']=r1; dec['r1_record']=lic['r1_record']; dec['draft']=lic['draft']
L=json.load(open(D+'/ledger.json'))
# Writes start here.
os.makedirs(out+'/evidence',exist_ok=True)
for fn,body,extra in [('evidence/security-environment.json',env,{"source_repository":"SovereignWebsite/Site__Agent__Security","source_commit":envc,"source_path":"site/factory/dinis-cruz/cl-2/security/licence/environment.json","signed_by":"cl-2.security@dinis","copied_at":T}),
                      ('evidence/r1.json',rec_raw,{"written_by":"cl-2.licence-to-operate@dinis","written_at":T})]:
    open(f'{out}/{fn}','wb').write(body); m['files']=[x for x in m['files'] if x['path']!=fn]
    m['files'].append({"path":fn,"sha256":hashlib.sha256(body).hexdigest(),**extra})
json.dump(dec,open(out+'/decision.json','w'),indent=2,ensure_ascii=False)
json.dump(lic,open(out+'/licence.json','w'),indent=2,ensure_ascii=False)
for fn in ['decision.json','licence.json']:
    b=open(f'{out}/{fn}','rb').read(); m['files']=[x for x in m['files'] if x['path']!=fn]
    m['files'].append({"path":fn,"sha256":hashlib.sha256(b).hexdigest(),"written_by":"cl-2.licence-to-operate@dinis","written_at":T})
json.dump(m,open(out+'/manifest.json','w'),indent=2,ensure_ascii=False)
L['licences'].append({"agent":aid,"generation":g,"session":f"https://claude.ai/code/{sess}","state":"issued","state_at":T,"by":"cl-2.licence-to-operate@dinis","folder":f"licences/{a}/{gen}/","licence":f"licences/{a}/{gen}/licence.json"})
json.dump(L,open(D+'/ledger.json','w'),indent=2,ensure_ascii=False); open(D+'/ledger.json','a').write('\n')
print('issued',aid)
