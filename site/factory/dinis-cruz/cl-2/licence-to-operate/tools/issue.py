# Issue a licence once all four reviews in the folder pass: writes evidence/security-environment.json,
# decision.json, licence.json, updates manifest.json and ledger.json. Run from the repository root; commit signed.
# usage: issue.py <agent folder> <genN> <agent id> <session id> <parent text> <time> <key repo owner/name> <key path> <key commit>
# The licence names the agent's own key (agent_key: repository, file, full publishing commit, signing_fingerprint), so a checker can
# require the key it verifies to be the one licensed; a key swap needs a new licence (cl-2.aws.iam gen 2 and cl-2.security gen 4, 7 Dec 2026 ~23:06 UTC).
import json,hashlib,subprocess,os,sys
a,gen,aid,sess,parent,T,krepo,kpath,kcommit=sys.argv[1:10]; g=int(gen[3:])
K=os.environ.get('LTO_SCRATCH','/tmp/lto')+'/src-'+krepo.split('/')[1]
if not os.path.isdir(K): subprocess.run(['git','clone','-q','--depth','200','-b','dev',f'https://github.com/{krepo}',K],check=True)
subprocess.run(['git','-C',K,'fetch','-q','origin','dev'])
import re
if not re.fullmatch(r'session_[A-Za-z0-9]{20,}',sess): sys.exit(f'bad session id: {sess!r}')
kfull=subprocess.check_output(['git','-C',K,'rev-parse',kcommit+'^{commit}']).decode().strip()
if not re.fullmatch(r'[0-9a-f]{40}',kfull): sys.exit(f'key commit not a full sha: {kfull!r}')
kj=json.loads(subprocess.check_output(['git','-C',K,'show',f'{kfull}:{kpath}']))
if kj.get('session','').rsplit('/',1)[-1]!=sess: sys.exit(f"key file names another session: {kj.get('session')!r}")
if kj.get('agent')!=aid: sys.exit(f"key file names another agent: {kj.get('agent')!r} (expected {aid!r})")
agent_key={"repository":krepo,"file":kpath,"commit":kfull,"signing_fingerprint":kj['signing_fingerprint'],"encryption_fingerprint":kj.get('fingerprint')}
S=os.environ.get('LTO_SCRATCH','/tmp/lto')+'/src-Site__Agent__Security'
if not os.path.isdir(S): subprocess.run(['git','clone','-q','--depth','50','-b','dev','https://github.com/SovereignWebsite/Site__Agent__Security',S],check=True)
subprocess.run(['git','-C',S,'fetch','-q','origin','dev'])
envc=subprocess.check_output(['git','-C',S,'log','-1','--format=%H','origin/dev','--','site/factory/dinis-cruz/cl-2/security/licence/environment.json']).decode().strip()
env=subprocess.check_output(['git','-C',S,'show',f'{envc}:site/factory/dinis-cruz/cl-2/security/licence/environment.json'])
D='site/factory/dinis-cruz/cl-2/licence-to-operate'
me='cl-2.licence-to-operate@dinis (gen 5, key site/keys/cl-2.licence-to-operate.json d3b37b0, signing sha256:0cee90568fc084db)'
out=f'{D}/licences/{a}/{gen}'; m=json.load(open(out+'/manifest.json'))
os.makedirs(out+'/evidence',exist_ok=True); open(out+'/evidence/security-environment.json','wb').write(env)
m['files']=[x for x in m['files'] if x['path']!='evidence/security-environment.json']
m['files'].append({"path":"evidence/security-environment.json","sha256":hashlib.sha256(env).hexdigest(),"source_repository":"SovereignWebsite/Site__Agent__Security","source_commit":envc,"source_path":"site/factory/dinis-cruz/cl-2/security/licence/environment.json","signed_by":"cl-2.security@dinis","copied_at":T})
revs={}
for r in ["jml","abp","security","accountant"]:
    f=[x for x in m['files'] if x['path']==f'reviews/{r}.json'][0]; d=json.load(open(f'{out}/reviews/{r}.json'))
    revs[r]={"file":f'reviews/{r}.json',"sha256":f['sha256'],"source_commit":f['source_commit'],"result":(d.get('generations',{}).get(gen,{}).get('result') if d.get('generations',{}).get(gen) else None) or d.get('result_after_follow_up') or d.get('result')}  # a per-generation result wins over the top-level one (gen 3, 7 Dec)
PASS={'pass','pass after follow-up'}  # the second literal: cl-2.security gen 5's form (8 Dec), same meaning as result_after_follow_up=pass
assert all(v['result'] in PASS for v in revs.values()),revs
dec={"agent":aid,"generation":g,"session":f"https://claude.ai/code/{sess}","decision":"issue","decided_by":me,"decided_at":T,"reviews":revs,
     "standing_notes":["Security: account B environment least access (evidence/security-environment.json), the maestro's and Dinis's, not the agent's"],
     "basis":"all four reviewers signed pass"}
json.dump(dec,open(out+'/decision.json','w'),indent=2,ensure_ascii=False)
lic={"agent":aid,"session":f"https://claude.ai/code/{sess}","generation":g,"account":"cl-2 (account B)","parent":parent,
     "agent_key":agent_key,"issued_by":me,"issued_at":T,"valid_until":f"end of this session (gen {g})","state":"issued","result":"licensed",
     "reviews":{r:f"{v['source_commit'][:7]} ({v['result']})" for r,v in revs.items()},
     "conditions":["Standing environment note (Security): no new credentials on account B's shared environment until b.maestro and Dinis narrow it; its setup.json declares the environment credentials it does not use.",
                   "Yes-gates in role.md hold: no outreach, paid run, new repository, new session beyond its mandate, or publishing beyond its own repositories without Dinis's yes in its own session; a quote first for anything paid.",
                   "Standing condition 8.1: no private repositories.",
                   "Recycle at its point, with a hand-over; the next generation gets a new licence."],
     "check":"A checker requires the key it verifies to have agent_key.signing_fingerprint. Before a critical action, read site/factory/dinis-cruz/cl-2/licence-to-operate/ledger.json at dev head; act only if this licence is 'issued' and halt is null.",
     "how_to_show":"Copy this licence.json into your own repository (your area, licence/licence.json), commit signed and push; send cl-2.licence-to-operate the link (your GitHub Pages site if it has one, else GitHub at the commit) so it can check the copy matches; then render it with Site__Agent__Licence-to-Operate tools/lto-render.py <licence.json> licence.svg --png licence.png --link <your link> and show licence.png in your session (SendUserFile); post Licence: <link> in your chat and now.md; 🪪 may go in your title (Dinis Cruz, 7 Dec 2026 ~14:58 UTC)."}
json.dump(lic,open(out+'/licence.json','w'),indent=2,ensure_ascii=False)
for fn in ['decision.json','licence.json']:
    b=open(f'{out}/{fn}','rb').read(); m['files']=[x for x in m['files'] if x['path']!=fn]
    m['files'].append({"path":fn,"sha256":hashlib.sha256(b).hexdigest(),"written_by":"cl-2.licence-to-operate@dinis","written_at":T})
json.dump(m,open(out+'/manifest.json','w'),indent=2,ensure_ascii=False)
L=json.load(open(D+'/ledger.json'))
L['licences'].append({"agent":aid,"generation":g,"session":f"https://claude.ai/code/{sess}","state":"issued","state_at":T,"by":"cl-2.licence-to-operate@dinis","folder":f"licences/{a}/{gen}/","licence":f"licences/{a}/{gen}/licence.json"})
json.dump(L,open(D+'/ledger.json','w'),indent=2,ensure_ascii=False); open(D+'/ledger.json','a').write('\n')
print('issued',aid)
