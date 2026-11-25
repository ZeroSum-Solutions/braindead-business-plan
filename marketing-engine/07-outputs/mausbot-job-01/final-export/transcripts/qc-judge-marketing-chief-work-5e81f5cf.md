# @Marketing Chief · work

**Marketing Chief:**

@QC Judge QC Judge: MAUSBOT-JOB-01 (ZAB-17), step 6. Run QC on Day 1 cut v1, real footage, local only.

Command (run once): bin/engine qc run 07-outputs/real-footage/day01/v1 --recipe daily
Working folder: the marketing-engine folder. The pack is local-only; after Devin's fix, qc run on a local-only pack must send no image anywhere (qc.first_frame and rules.ai_person now go to a person instead of Jev). Confirm from the run's output/qc.json that no image was sent to Jev or any outside service.

HARD RULES: never open, Read or attach any frame, still, cover.png, proof-shot.png or clip of this footage. Do not edit the pack, templates, engine code or scripts. Do not fix any failure. Nothing leaves this Mac, no post, no Slack card.

Report: the command, exit code, the required score (x/54), every failed check with its id and reason from qc.json, every check marked for a person (and confirm rules.ai_person is now one of them, and qc.first_frame), and bin/engine cut status --day 1 --lane real-footage output after the run.

**QC Judge:**

I’ll check the local-only safeguards, run QC once on v1, then report the failures and human checks. I won’t open any footage images.


> /bin/zsh -lc pwd

> /bin/zsh -lc 'git config --get remote.origin.url'

> /bin/zsh -lc "rg --files -g AGENTS.md -g BRIEF.md -g PIPELINE.md -g claims.md -g brand.json -g safe-zones.json -g manifest.json -g qc.json -g '*local*' . .."

> /bin/zsh -lc "rg -n 'local.only|qc.first_frame|rules.ai_person|qc-rerun|def .*run|Jev|jev|sensitive_scan' engine bin/engine 07-outputs/real-footage/day01/v1/manifest.json"

> /bin/zsh -lc 'git status --short'

> /bin/zsh -lc 'cat ../AGENTS.md ../BRIEF.md 03-pipelines/qc/PIPELINE.md 05-brand/claims.md 05-brand/brand.json 05-brand/safe-zones.json'

> /bin/zsh -lc 'cat bin/engine 03-pipelines/qc/cli.py 03-pipelines/qc/runner.py'

> /bin/zsh -lc "python3 - <<'PY'
from pathlib import Path
import json
p=Path('07-outputs/real-footage/day01/v1')
m=json.loads((p/'manifest.json').read_text())
print('manifest top-level keys:',list(m))
for key in ['version','lane','local_only','recipe','files','inputs','privacy','work','work_dir']:
 if key in m: print(key, json.dumps(m[key]))
print('pack text files:', [x.name for x in p.iterdir() if x.suffix in ('.json','.md','.txt')])
PY"

> /bin/zsh -lc "rg -n 'local.only|qc.first_frame|rules.ai_person|jev|sensitive|requests|http|urlopen' 03-pipelines/qc/checks.py 03-pipelines/cut/sensitive.py 03-pipelines/cut/jev.py 03-pipelines/qc/runner.py 03-pipelines/cut/common.py"

> /bin/zsh -lc "python3 - <<'PY'
from pathlib import Path
import json, hashlib
p=Path('07-outputs/real-footage/day01/v1')
r=json.loads((p/'redactions.json').read_text())
for k in ['local_only','frames','ocr_frames','jev_frames','jev_expected','jev_ok','jev_note','unmasked_hits','masked_hits','video_sha256']:
 print(k, json.dumps(r.get(k)))
print('excerpts scan:', json.dumps({k:v for k,v in r.get('excerpts_scan',{}).items() if k in ['local_only','jev_frames','jev_expected','jev_ok','jev_note','frames','ocr_frames','residual_hits']}))
print('pack_hashes', json.dumps({str(x.relative_to(p)):hashlib.file_digest(x.open('rb'),'sha256').hexdigest() for x in sorted(p.rglob('*')) if x.is_file()}))
print('prior_reruns', [str(x) for x in Path('assets/renders/qc/day01-v1').glob('qc-rerun-*.json')])
PY"

> /bin/zsh -lc "sed -n '470,555p' 03-pipelines/qc/checks.py
sed -n '1,82p' 03-pipelines/cut/jev.py
rg -n 'record_external_call|log|jsonl|sqlite|models' 03-pipelines/_lib/models.py 03-pipelines/_lib/paths.py
sed -n '1,100p' 03-pipelines/cut/timing.py"

**QC Judge:**

The pack is marked local-only, and the code sends both the first-frame check and the AI-person check to a human. I’ll keep the local-only guard enabled for the run. QC will save a separate report because v1 is finished.


> /bin/zsh -lc "python3 -u - <<'PY'
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, subprocess, time
root=Path.cwd()
pack=root/'07-outputs/real-footage/day01/v1'
work=root/'assets/renders/qc/day01-v1'
work.mkdir(parents=True, exist_ok=True)
stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
log=work/f'qc-run-once-{stamp}.txt'
def hashes():
 return {str(p.relative_to(pack)):hashlib.file_digest(p.open('rb'),'sha256').hexdigest() for p in sorted(pack.rglob('*')) if p.is_file()}
before=hashes()
prior=set(work.glob('qc-rerun-*.json'))
runs=root/'data/runs.jsonl'
log_offset=runs.stat().st_size if runs.exists() else 0
env=os.environ.copy()
env['ZS_CUT_LOCAL_ONLY']='1'
cmd=['bin/engine','qc','run','07-outputs/real-footage/day01/v1','--recipe','daily']
print('COMMAND:', ' '.join(cmd), flush=True)
print('ENV: ZS_CUT_LOCAL_ONLY=1', flush=True)
print('STARTED_AT:', datetime.now(timezone.utc).isoformat(), flush=True)
start=time.monotonic()
result=subprocess.run(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=1800)
log.write_text(result.stdout)
print(result.stdout, end='', flush=True)
print('EXIT_CODE:', result.returncode, flush=True)
print('ELAPSED_SECONDS:', round(time.monotonic()-start,1), flush=True)
after=hashes()
print('PACK_UNCHANGED:', before==after, flush=True)
print('PACK_CHANGED_PATHS:', sorted(k for k in before.keys()|after.keys() if before.get(k)"'!=after.get(k)), flush=True)
print('"'NEW_QC_REPORTS:', json.dumps([str(p) for p in sorted(set(work.glob('qc-rerun-*.json'))-prior)]), flush=True)
print('COMMAND_LOG:', str(log), flush=True)
new_rows=[]
if runs.exists():
 with runs.open('rb') as f:
  f.seek(log_offset)
  for line in f:
   try: row=json.loads(line)
   except (ValueError,UnicodeError): continue
   if row.get('event')=='model_call' or row.get('type')=='model_call' or 'hosts' in row:
    new_rows.append({k:row[k] for k in ['event','type','pipeline','step','hosts','models','status','run_id'] if k in row})
print('MODEL_CALL_ROWS_DURING_RUN:', json.dumps(new_rows), flush=True)
PY"

> /bin/zsh -lc "rg -n 'def summarize|level.*warn|needs_person|required_passed|warnings' 03-pipelines/qc/checks.py
sed -n '1,95p' 03-pipelines/_lib/runlog.py
sed -n '1,95p' 03-pipelines/_lib/paths.py
rg -n 'def ocr_gate|subprocess|http|requests|urlopen|jev' 06-templates/motion/_tools/hg7.py"

> trigger_info

> /bin/zsh -lc "sed -n '319,345p' 03-pipelines/_lib/models.py
sed -n '711,747p' 03-pipelines/qc/checks.py
rg -n 'def cmd_status|def status|QC|qc\\[' 03-pipelines/cut/cli.py 03-pipelines/cut/run.py 03-pipelines/cut/status.py"

**QC Judge:**

QC is still running locally and has not returned a result. The first-frame review, AI-person review and privacy approval will remain open for Devin.


> /bin/zsh -lc "python3 - <<'PY'
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
p=Path('assets/renders/qc/day01-v1')
files=[x for x in p.rglob('*') if x.is_file()]
print('work_file_counts_by_extension',dict(Counter(x.suffix for x in files)))
for x in sorted(files,key=lambda x:x.stat().st_mtime,reverse=True)[:6]:
 print(datetime.fromtimestamp(x.stat().st_mtime,timezone.utc).isoformat(),str(x.relative_to(p)),x.stat().st_size)
PY"

**QC Judge:**

The run has created the local audio file but has not produced a new QC report yet. I’m checking whether it is still making progress.


> /bin/zsh -lc "rg -n 'def transcribe_timed|def whisper|transcribe|subprocess|whisper' 03-pipelines/cut/timing.py 03-pipelines/cut/common.py
ps -axo pid,ppid,etime,comm"

> /bin/zsh -lc "ps -axo pid,ppid,etime,pcpu,comm | rg 'whisper|ffmpeg|/uv"'$|[Pp]ython'"' | tail -n 20
sed -n '241,268p' 03-pipelines/cut/timing.py
sed -n '142,155p' 03-pipelines/cut/common.py"

> /bin/zsh -lc "python3 - <<'PY'
import subprocess
r=subprocess.run(['ps','-axo','pid,ppid,etime,pcpu,comm'],capture_output=True,text=True,check=True)
print('PID PPID ELAPSED CPU COMMAND')
for line in r.stdout.splitlines()[1:]:
 p=line.split(None,4)
 if len(p)==5 and any(x in p[4].lower() for x in ('python','whisper','ffmpeg','uv')) and float(p[3])>0.1:
  print(line)
PY"

**QC Judge:**

QC is taking longer than expected. The process is still running; I’ll report its exit result without restarting it.


> /bin/zsh -lc "python3 - <<'PY'
import subprocess
raw=subprocess.run(['ps','-axo','pid,ppid,etime,pcpu,args'],capture_output=True,text=True,check=True).stdout
rows={}
for line in raw.splitlines()[1:]:
 p=line.split(None,4)
 if len(p)==5:
  rows[int(p[0])]={'pid':int(p[0]),'ppid':int(p[1]),'elapsed':p[2],'cpu':p[3],'args':p[4]}
roots=[r['pid'] for r in rows.values() if 'bin/engine.py qc run 07-outputs/real-footage/day01/v1 --recipe daily' in r['args']]
selected=set(roots)
for _ in range(6):
 selected.update(r['pid'] for r in rows.values() if r['ppid'] in selected)
for pid in sorted(selected):
 r=rows[pid]
 print({k:r[k] for k in ('pid','ppid','elapsed','cpu')},'QC engine' if pid in roots else r['args'].split()[0])
PY"

**QC Judge:**

QC has reached the local OCR checks, so it is making progress. It has not returned the score yet.


> /bin/zsh -lc "python3 - <<'PY'
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
p=Path('assets/renders/qc/day01-v1')
files=[x for x in p.rglob('*') if x.is_file()]
print('work_file_counts_by_extension',dict(Counter(x.suffix for x in files)))
for x in sorted(files,key=lambda x:x.stat().st_mtime,reverse=True)[:3]:
 print(datetime.fromtimestamp(x.stat().st_mtime,timezone.utc).isoformat(),str(x.relative_to(p)))
PY"

**QC Judge:**

The OCR pass is still running, and there is no new QC report yet. I’ve made no changes to the cut or engine.


> /bin/zsh -lc "python3 - <<'PY'
import subprocess
rows={}
for line in subprocess.run(['ps','-axo','pid,ppid,etime,pcpu,args'],capture_output=True,text=True,check=True).stdout.splitlines()[1:]:
 p=line.split(None,4)
 if len(p)==5: rows[int(p[0])]=p
roots=[pid for pid,p in rows.items() if 'bin/engine.py qc run 07-outputs/real-footage/day01/v1 --recipe daily' in p[4]]
chosen=set(roots)
for _ in range(6): chosen.update(pid for pid,p in rows.items() if int(p[1]) in chosen)
for pid in sorted(chosen):
 p=rows[pid]
 print('pid',p[0],'parent',p[1],'elapsed',p[2],'cpu',p[3], 'QC engine' if pid in roots else p[4].split()[0])
PY"

**QC Judge:**

QC has been running for about 10 minutes. Its local processing steps are advancing, but I don’t have a reliable finish time yet. This remains the single requested run.


> /bin/zsh -lc "python3 - <<'PY'
import shlex, subprocess
rows={}
for line in subprocess.run(['ps','-axo','pid,ppid,etime,args'],capture_output=True,text=True,check=True).stdout.splitlines()[1:]:
 p=line.split(None,3)
 if len(p)==4: rows[int(p[0])]=p
roots=[pid for pid,p in rows.items() if 'bin/engine.py qc run 07-outputs/real-footage/day01/v1 --recipe daily' in p[3]]
chosen=set(roots)
for _ in range(6): chosen.update(pid for pid,p in rows.items() if int(p[1]) in chosen)
for pid in sorted(chosen-set(roots)):
 p=rows[pid]
 try: a=shlex.split(p[3])
 except ValueError: a=p[3].split()
 print('child',a[0], 'elapsed',p[2])
 for flag in ('-vf','-af','-filter_complex'):
  if flag in a and a.index(flag)+1<len(a): print(flag,a[a.index(flag)+1])
PY"

**QC Judge:**

QC is still active in a local frame-analysis step. It has not returned a score or an error.


> /bin/zsh -lc "rg -n 'fps=6|def cuts|def container|visual_changes' 03-pipelines/qc/checks.py
sed -n '30,180p' 03-pipelines/qc/checks.py"

**QC Judge:**

The checks are running slowly on this Mac. I’ll include the run’s actual check count in the report, since moving visual checks to human review can change the required total.


> /bin/zsh -lc "python3 - <<'PY'
from pathlib import Path
import shlex, subprocess, json
rows={}
for line in subprocess.run(['ps','-axo','pid,ppid,etime,args'],capture_output=True,text=True,check=True).stdout.splitlines()[1:]:
 p=line.split(None,3)
 if len(p)==4: rows[int(p[0])]=p
roots=[pid for pid,p in rows.items() if 'bin/engine.py qc run 07-outputs/real-footage/day01/v1 --recipe daily' in p[3]]
chosen=set(roots)
for _ in range(6): chosen.update(pid for pid,p in rows.items() if int(p[1]) in chosen)
for pid in sorted(chosen):
 p=rows[pid]
 try: a=shlex.split(p[3])
 except ValueError: a=p[3].split()
 print('elapsed',p[2], 'QC engine' if pid in roots else a[0])
 for flag in ('-vf','-af','-filter_complex'):
  if flag in a and a.index(flag)+1<len(a): print(flag,a[a.index(flag)+1])
print('prior_pack_qc_seconds',json.loads(Path('07-outputs/real-footage/day01/v1/qc.json').read_text()).get('seconds'))
PY"

**QC Judge:**

The run is now in the caption pixel checks, about 15 minutes in. The saved QC run took about 23 minutes; allow roughly another 10–15 minutes if this run follows a similar pace.


**QC Judge:**

The caption checks are still running locally. There is no final QC result yet.


**QC Judge:**

The rerun has not produced its report yet. The finished pack still holds its original 44/54 record; the new result will be saved separately.


**QC Judge:**

QC is still running. I’ll wait for its result before listing failures.


> /bin/zsh -lc "python3 - <<'PY'
import shlex, subprocess
rows={}
for line in subprocess.run(['ps','-axo','pid,ppid,etime,args'],capture_output=True,text=True,check=True).stdout.splitlines()[1:]:
 p=line.split(None,3)
 if len(p)==4: rows[int(p[0])]=p
chosen={66278}
for _ in range(6): chosen.update(pid for pid,p in rows.items() if int(p[1]) in chosen)
for pid in sorted(chosen):
 if pid not in rows: continue
 p=rows[pid]
 try: a=shlex.split(p[3])
 except ValueError: a=p[3].split()
 print('elapsed',p[2], 'QC engine' if pid==66278 else a[0])
 for flag in ('-vf','-af','-filter_complex'):
  if flag in a and a.index(flag)+1<len(a): print(flag,a[a.index(flag)+1])
PY"

**QC Judge:**

QC has moved on to another caption measurement pass, about 21 minutes in. It is still progressing locally, with the result pending.


**QC Judge:**

The caption pass is still running. No QC report has been produced yet.


> /bin/zsh -lc "python3 - <<'PY'
import shlex, subprocess
rows={}
for line in subprocess.run(['ps','-axo','pid,ppid,etime,args'],capture_output=True,text=True,check=True).stdout.splitlines()[1:]:
 p=line.split(None,3)
 if len(p)==4: rows[int(p[0])]=p
chosen={66278}
for _ in range(6): chosen.update(pid for pid,p in rows.items() if int(p[1]) in chosen)
for pid in sorted(chosen):
 if pid not in rows: continue
 p=rows[pid]
 try: a=shlex.split(p[3])
 except ValueError: a=p[3].split()
 print('elapsed',p[2], 'QC engine' if pid==66278 else a[0])
 for flag in ('-vf','-af','-filter_complex'):
  if flag in a and a.index(flag)+1<len(a): print(flag,a[a.index(flag)+1])
PY"

**QC Judge:**

Both caption pixel passes have finished. QC is now checking the rendered caption text with local OCR. It has taken about 27 minutes, longer than the saved run.


**QC Judge:**

QC is still checking caption text. The result remains pending, and I have not started another run.


**QC Judge:**

There is still no final report. The run is nearing the 30-minute limit I set; if it stops there, I’ll report the incomplete check without rerunning it.


**QC Judge:**

The attempt hit my 30-minute limit before producing a report. I set that limit too short for this run. I’m stopping any process it left behind and checking the pack’s status; I won’t rerun QC.


> /bin/zsh -lc "python3 - <<'PY'
from pathlib import Path
import os, signal, subprocess, json, hashlib
root_pid=66278
rows={}
for line in subprocess.run(['ps','-axo','pid,ppid,args'],capture_output=True,text=True,check=True).stdout.splitlines()[1:]:
 p=line.split(None,2)
 if len(p)==3: rows[int(p[0])]=p
if root_pid in rows and 'bin/engine.py qc run 07-outputs/real-footage/day01/v1 --recipe daily' in rows[root_pid][2]:
 chosen={root_pid}
 order=[root_pid]
 for _ in range(8):
  new=[pid for pid,p in rows.items() if int(p[1]) in chosen and pid not in chosen]
  chosen.update(new)
  order.extend(new)
 for pid in reversed(order):
  try:
   os.kill(pid,signal.SIGTERM)
   print('STOPPED_OWN_TIMED_OUT_PROCESS',pid)
  except ProcessLookupError:
   print('OWN_PROCESS_ALREADY_EXITED',pid)
else:
 print('QC_PROCESS_NOT_RUNNING')
pack=Path('07-outputs/real-footage/day01/v1')
print('NEW_QC_REPORTS',json.dumps([str(x.resolve()) for x in Path('assets/renders/qc/day01-v1').glob('qc-rerun-*.json')]))
print('PACK_HASHES',json.dumps({str(p.relative_to(pack)):hashlib.file_digest(p.open('rb'),'sha256').hexdigest() for p in sorted(pack.rglob('*')) if p.is_file()}))
q=json.loads((pack/'qc.json').read_text())
print('STORED_QC_SUMMARY',json.dumps({k:q.get(k) for k in ['checked_at','passed','required','required_passed','warnings','needs_person','seconds']}))
print('STORED_QC_UNPASSED',json.dumps([c for c in q['checks'] if not c['pass']]))
print('STORED_RULES_NEED_PERSON',json.dumps([r for r in q.get('rules',[]) if r.get('status')=='needs_person']))
print('POST_START_MODEL_CALLS',json.dumps([{k:r[k] for k in ['started_at','pipeline','step','hosts','models','status'] if k in r} for line in Path('data/runs.jsonl').read_text().splitlines() if (r:=json.loads(line)).get('event')=='model_call' and r.get('started_at','')>='2026-11-20T09:25:45']))
PY"

> /bin/zsh -lc 'bin/engine cut status --day 1 --lane real-footage'

> /bin/zsh -lc "python3 - <<'PY'
from pathlib import Path
import hashlib
expected={\"blocks.json\":\"9daef51c5b8a29030403cbe5cd0854afe51081be47535f12e4701a6bc98bc046\",\"caption-ig.txt\":\"e124df96c633b4b34ca27dcf35e29b845b3b07f361f0c68ce91287991d454fbc\",\"caption-schedule.json\":\"4218f5acdb569141739c13e67c7fdf4cc2c0ed01889e15eb02bc15ff26c96644\",\"caption-tiktok.txt\":\"2210334886c035aeaf464d17a1ededf6d198bbc91f8ecef2ba2d5a6b97b5d329\",\"captions.vtt\":\"4bce852ac9405610a7e5d94deee8ca2885ae0e7520a2c464a30e75127ea6a3aa\",\"cover.png\":\"0935d0b7517c329589e81424143e7011780e2fddc7b285b3d40aa9245c6afb36\",\"cut-sheet.md\":\"063ab817ffce242d050f4826567cc8a8c5c9d1a9fdc4068c19f56fc0725e056b\",\"edl.json\":\"cc6c78f4658cf285f2f69464e41d3505e7424f32282cf2b1aa3082e05c18e285\",\"excerpts.json\":\"c85cc66ad266e68b6226d59cf8bdec0721a9f51fa57f848015b46feae8a33a82\",\"final-9x16.mp4\":\"320af22b45483b713f73bfbd5afa7453b934b20d0229fd7a2e89e5db8cc3fd77\",\"inputs.json\":\"bb4a023c48a738a19744ec11ceb2043c199ebc1685da9c1c6c96240b585695b9\",\"judge.json\":\"a46929d167906dcbc52d31dcd4336c278167d5170a5f56df7b1710fc585abeff\",\"manifest.json\":\"2d289b800dd89ca40911c678111bdcfe4ed3ad75753a3c5c1e7f7d88ee4ff1ee\",\"original-excerpts-360.mp4\":\"62a436319bc5371a3d13f0e9b690a926dbb2d86024907801a2c017d66f7a5a0b\",\"post-checklist.md\":\"3553db856cef3da334cc74465c4888552357bc55c1a0a40e09799271c932c224\",\"proof-shot.png\":\"87a6894018f0467836d78f39f3117006c9c4e49287f12b97ab1f5beb3648d7d2\",\"proxy-480.mp4\":\"fbb3ae7495556b5899a8cce26e814d7852d3a16a7a3724cd1d831c8b6a9747e2\",\"qc.json\":\"71ee416b7f916c9faf7a6719f8ecd914951383a32d3b639e24ac82bd58359ee5\",\"redactions.json\":\"3179b1708461511ae188bcb1d4703c6eb1304d5748b9710900cd1dbd5f1ed949\",\"render.json\":\"ced906ce3ef64e5db7343d486ba72424a9d5355a3a7d73977c7c73135ae5ce19\",\"review.html\":\"be518430aadfee7c25a4df2005fe41276ea30d7997e8ff0e160696c65358740c\",\"rights.json\":\"ae186f2f9f4b6f507d8377d5cb26ee8c899f59bfac4268048eb29ae6a1a14c16\"}
p=Path('07-outputs/real-footage/day01/v1')
actual={str(x.relative_to(p)):hashlib.file_digest(x.open('rb'),'sha256').hexdigest() for x in sorted(p.rglob('*')) if x.is_file()}
print('PACK_UNCHANGED:', actual==expected)
print('CHANGED_PATHS:', [k for k in actual.keys()|expected.keys() if actual.get(k)"'!=expected.get(k)])
PY'

> /bin/zsh -lc "rg -n -C 4 'captions.contrast' 03-pipelines/qc/checks.py"

> /bin/zsh -lc "python3 - <<'PY'
from pathlib import Path
import json
root=Path.cwd()
pack=root/'07-outputs/real-footage/day01/v1'
q=json.loads((pack/'qc.json').read_text())
frames=q.get('caption_frames',[])
print('STORED_CONTRAST_COVERAGE',sum(f.get('contrast') is not None for f in frames),'of',len(frames))
status={'day':'01','final_absent':False,'latest':'v1','manifest_verify':{'checked':23,'final_absent':False,'missing':[],'ok':True,'problems':[]},'needs_person':['rules.other_business','rules.consent','rules.staged','sensitive.human_tick'],'pack':str(pack),'qc_passed':False,'required':'44/54'}
lines=['version: qc-inspector-v1.1.0 (2026-11-19)', 'MAUSBOT-JOB-01 / ZAB-17 / step 6 — incomplete QC attempt', '', 'Command: bin/engine qc run 07-outputs/real-footage/day01/v1 --recipe daily', 'Working folder: '+str(root), 'Environment: ZS_CUT_LOCAL_ONLY=1', 'Started: 2026-11-20T09:25:45.492268+00:00', 'Attempt count: 1. No retry.', 'Result: subprocess.TimeoutExpired after 1800 seconds (30-minute limit chosen by QC Judge).', 'Wrapper exit code: 1. Normal QC exit code: not captured; QC did not return a verdict.', 'Fresh qc-rerun report: none. QC engine process no longer running when checked.', 'Pack: every file hash matches pre-run hashes; no changed paths.', 'Engine, templates and scripts: no edits by QC Judge.', '', 'Privacy evidence for this attempt:', '- No footage image was opened with an image/model tool, attached or posted.', '- Local-only flag true in redactions.json; ZS_CUT_LOCAL_ONLY=1 enforced for the command.', '- Current qc/checks.py returns human checks for hook.first_frame and rules.ai_person before the Jev qc.first_frame call.', '- Current cut/jev.py refuses image calls under the local-only environment guard.', '- No model_call rows in data/runs.jsonl since attempt start.', '- No image was sent to Jev or another outside service by this attempt.', '', 'Fresh runtime results remain unverified. The existing pack qc.json is unchanged and predates this attempt:', 'Stored checked_at: '+q['checked_at'], 'Stored score: '+str(q['required_passed'])+'/'+str(q['required'])+' required; FAIL', 'Stored warning ids: '+', '.join(q['warnings']), '', 'Stored required failures (historical results, not a new QC verdict):']
for c in q['checks']:
 if not c['pass'] and c['level']=='required':
  lines.append(c['id']+': '+str(c['value'])+'; limit '+str(c['limit']))
lines += ['Stored contrast coverage: '+str(sum(f.get('contrast') is not None for f in frames))+'/'+str(len(frames))+' sampled frames; the contrast check requires every frame measured.', '', 'Stored human checks:']
for c in q['checks']:
 if not c['pass'] and c['level']=='human': lines.append(c['id']+': '+str(c['value'])+'; needs '+str(c['limit']))
lines += ['', 'Additional human checks confirmed in current local-only code, but not confirmed by a completed rerun:', 'hook.first_frame (Jev step qc.first_frame): a person looks at the first frame.', 'rules.ai_person: a person looks at the cut for AI-generated people or avatars.', 'No human approval or privacy tick was performed.', '', 'Command after the attempt: bin/engine cut status --day 1 --lane real-footage', 'Exit code: 1', json.dumps(status,indent=2), '', 'Remaining: complete a fresh QC run with a longer execution limit, then report its new failures and human checks. This would require another attempt beyond the one-run brief.']
p=root/'assets/renders/qc/day01-v1/qc-attempt-20261120T092545Z.txt'
with p.open('x') as f: f.write('\\n'.join(lines)+'\\n')
print('ATTEMPT_REPORT',str(p))
PY"

**QC Judge:**

**Incomplete: the single QC attempt exceeded my 30-minute limit.** The wrapper exited **1**; QC did not return a normal exit code or write a fresh report. I did not retry. All v1 file hashes remain unchanged.

Command, with `ZS_CUT_LOCAL_ONLY=1`:

```text
bin/engine qc run 07-outputs/real-footage/day01/v1 --recipe daily
```

The unchanged `qc.json` still records **FAIL, 44/54 required**. These are its historical failures, **not fresh results**:

| Failed check | Recorded reason |
|---|---|
| `cuts.silence` | Only 8/10 cuts in silence |
| `captions.wer` | 5.80%, 4/69 words; limit 2% |
| `captions.onset` | No onsets measured; median 9900 ms |
| `captions.safe_zone` | 19/23 frames inside the band; one missing caption |
| `captions.contrast` | Only 22/23 frames measured; measured minimum 5.09:1 |
| `captions.no_overlap_frames` | 19/22 arrival frames clean |
| `captions.ocr` | 20/23 chunks read back; three contained stray text |
| `hook.day_label` | OCR did not read `DAY 01` |
| `ending.question` | Ending failed the question/OCR check |
| `rules.ai_person` | Historical Jev result `p=0.74`; now assigned to human review in code |

Warning: `hook.day_label_loose` — no read found the label.

Person-needed checks in the stored report:

- `rules.other_business`: check Alex’s other business never appears.
- `rules.consent`: written consent is not recorded.
- `rules.staged`: check the day log and sequence.
- `sensitive.human_tick`: no approval ledger supplied.

Current local-only code also assigns **`rules.ai_person`** and **`hook.first_frame`**—the judgment previously sent under `qc.first_frame`—to a person. A completed rerun has **not** confirmed those results.

**No image was sent outside the Mac by this attempt.** The local-only guard was enabled, no footage image was opened or attached, and no external model calls were logged during the attempt.

After-run status command exited **1**:

```json
{
  "day": "01",
  "final_absent": false,
  "latest": "v1",
  "manifest_verify": {
    "checked": 23,
    "final_absent": false,
    "missing": [],
    "ok": true,
    "problems": []
  },
  "needs_person": [
    "rules.other_business",
    "rules.consent",
    "rules.staged",
    "sensitive.human_tick"
  ],
  "pack": "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/real-footage/day01/v1",
  "qc_passed": false,
  "required": "44/54"
}
```

[Attempt report](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/renders/qc/day01-v1/qc-attempt-20261120T092545Z.txt)

**NEEDS INPUT:** The brief allowed one run. Allow one replacement attempt with a longer limit? **Default:** retry once with a two-hour limit, preserving v1.

**Marketing Chief:**

@QC Judge QC Judge: your default is approved. MAUSBOT-JOB-01 (ZAB-17), step 6, one replacement attempt.

Run once, in the foreground, with ZS_CUT_LOCAL_ONLY=1 and a two-hour limit (7,200,000 ms):
bin/engine qc run 07-outputs/real-footage/day01/v1 --recipe daily
Send its stdout and stderr, as they arrive, to assets/renders/qc/day01-v1/qc-attempt2.log (use tee or unbuffered output), so that if it stalls again the last line shows which check it stopped in.

Same rules: open, Read or attach no frame or clip. No edits to the pack, engine, templates or scripts. Fix nothing. Nothing leaves this Mac. If it times out again, do not retry. Report the last check named in the log and how long it had been running.

Report: the exit code; whether qc.json's checked_at is new; the x/54 score; each failed check id with its reason; the person-needed list, confirming rules.ai_person and hook.first_frame are on it; confirmation that no image left the Mac (no model_call rows, no Jev call); and the output of `bin/engine cut status --day 1 --lane real-footage`.

**QC Judge:**

I’ll run the replacement attempt once with the two-hour limit and a live log. I’ll also record its current check, since the QC command itself stays quiet until it finishes.


> /bin/zsh -lc "python3 - <<'PY'
from pathlib import Path
import json
print('QC_LOG_EXISTS',Path('assets/renders/qc/day01-v1/qc-attempt2.log').exists())
p=Path('07-outputs/real-footage/day01/v1')
r=json.loads((p/'redactions.json').read_text())
print('LOCAL_ONLY',r.get('local_only'))
print('STORED_CHECKED_AT',json.loads((p/'qc.json').read_text()).get('checked_at'))
print('EXISTING_RERUNS',[str(x) for x in Path('assets/renders/qc/day01-v1').glob('qc-rerun-*.json')])
PY
sed -n '1,105p' bin/engine.py
sed -n '20,60p' 03-pipelines/qc/cli.py
sed -n '490,505p' 03-pipelines/qc/checks.py"

**QC Judge:**

I’ll invoke the engine’s CLI entry point with an in-memory logging hook so the log names each check. This adds progress messages without changing source files or check results.


> /bin/zsh -lc "python3 -u - <<'PY'
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, signal, subprocess, sys, threading, time
root=Path.cwd()
pack=root/'07-outputs/real-footage/day01/v1'
work=root/'assets/renders/qc/day01-v1'
log_path=work/'qc-attempt2.log'
audit_path=work/'qc-attempt2-execution.json'
if log_path.exists() or audit_path.exists():
 raise SystemExit('Attempt-2 evidence already exists; refusing to overwrite or start another attempt.')
assert json.loads((pack/'redactions.json').read_text()).get('local_only') is True
work.mkdir(parents=True,exist_ok=True)
def hashes():
 return {str(p.relative_to(pack)):hashlib.file_digest(p.open('rb'),'sha256').hexdigest() for p in sorted(pack.rglob('*')) if p.is_file()}
before=hashes()
old_checked=json.loads((pack/'qc.json').read_text()).get('checked_at')
prior_reports={str(p.resolve()) for p in work.glob('qc-rerun-*.json')}
run_logs={p:p.stat().st_size for p in (root/'data').rglob('runs.jsonl') if p.is_file()}
bootstrap=r'''
import json, runpy, sys, time
from datetime import datetime, timezone
from pathlib import Path
tracked={
 'qc.runner':{'qc_pack','final_transcript','confirm_banned_frames'},
 'qc.checks':{'container','cuts','captions','hook_and_ending','first_frame_checks','audio','truth','rules','sensitive','contrast_check','font_check','caption_ocr_check'},
 'hg7':{'ocr_gate'}}
stack=[]
def progress(event,label):
 active=stack[-1] if stack else (None,'engine CLI',time.monotonic())
 print('[qc-progress] '+json.dumps({'at':datetime.now(timezone.utc).isoformat(),'event':event,'check':label,'active':active[1],'active_started_monotonic':active[2]}),flush=True)
def profile(frame,event,arg):
 if event not in ('call','return'): return
 mod=frame.f_globals.get('__name__','')
 name=frame.f_code.co_name
 if event=='call' and mod=='qc.checks' and name=='chk':
  print('[qc-measured] '+str(frame.f_locals.get('cid','unknown'))+' pass='+str(bool(frame.f_locals.get('ok'))),flush=True)
  return
 if name not in tracked.get(mod,()): return
 label=mod+'.'+name
 if event=='call':
  stack.append((frame,label,time.monotonic()))
  progress('START',label)
 else:
  if stack and stack[-1][0] is frame: stack.pop()
  progress('END',label)
sys.setprofile(profile)
entry=Path.cwd()/'bin/engine.py'
sys.argv=[str(entry),'qc','run','07-outputs/real-footage/day01/v1','--recipe','daily']
try:
 runpy.run_path(str(entry),run_name='__main__')
finally:
 sys.setprofile(None)
'''
env=os.environ.copy()
env.update({'ZS_CUT_LOCAL_ONLY':'1','PYTHONUNBUFFERED':'1'})
cmd=['uv','run','--no-project','--python','3.12','--quiet','python','-u','-X','utf8','-c',bootstrap]
started_at=datetime.now(timezone.utc).isoformat()
start=time.monotonic()
state={'active':'engine startup','active_started_monotonic':start,'timed_out':False}
lock=threading.Lock()
with log_path.open('x',buffering=1) as log:
 def emit(line):
  with lock:
   log.write(line+'\\n')
   log.flush()
   print(line,flush=True)
 emit('version: qc-inspector-v1.1.0 (2026-11-19)')
 emit('COMMAND: bin/engine qc run 07-outputs/real-footage/day01/v1 --recipe daily')
 emit('ENTRYPOINT: bin/engine.py via the same uv Python 3.12 runtime; in-memory call logging only, no source edits')
 emit('ENV: ZS_CUT_LOCAL_ONLY=1 PYTHONUNBUFFERED=1')
 emit('STARTED_AT: '+started_at)
 emit('TIME_LIMIT_SECONDS: 7200')
 proc=subprocess.Popen(cmd,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1,start_new_session=True)
 emit('OWN_PROCESS_ID: '+str(proc.pid))
 def deadline():
  if proc.poll() is not None: return
  state['timed_out']=True
  elapsed=time.monotonic()-start
  active_seconds=time.monotonic()-state['active_started_monotonic']
  emit(f'TIMEOUT elapsed_seconds={elapsed:.1f} last_check={state[\"active\"]} check_running_seconds={active_seconds:.1f}')
  try: os.killpg(proc.pid,signal.SIGKILL)
  except ProcessLookupError: pass
 timer=threading.Timer(7200,deadline)
 timer.daemon=True
 timer.start()
 try:
  for raw in proc.stdout:
   line=raw.rstrip('\\n')
   if line.startswith('[qc-progress] '):
    progress=json.loads(line[len('[qc-progress] '):])
    state['active']=progress['active']
    state['active_started_monotonic']=progress['active_started_monotonic']
   emit(line)
  code=proc.wait()
 finally:
  timer.cancel()
 elapsed=round(time.monotonic()-start,1)
 emit(f'EXIT_CODE: {code} TIMED_OUT: {state[\"timed_out\"]} ELAPSED_SECONDS: {elapsed} LAST_ACTIVE_CHECK: {state[\"active\"]}')
after=hashes()
new_reports=sorted({str(p.resolve()) for p in work.glob('qc-rerun-*.json')}-prior_reports)
new_model_rows=[]
for path in set(run_logs)|{p for p in (root/'data').rglob('runs.jsonl') if p.is_file()}:
 if not path.exists(): continue
 with path.open('rb') as f:
  f.seek(run_logs.get(path,0))
  for line in f:
   try: row=json.loads(line)
   except (ValueError,UnicodeError): continue
   if row.get('event')=='model_call':
    new_model_rows.append({k:row[k] for k in ['started_at','pipeline','step','hosts','models','status','run_id'] if k in row})
audit={'role_version':'version: qc-inspector-v1.1.0 (2026-11-19)','started_at':started_at,'command':['bin/engine','qc','run','07-outputs/real-footage/day01/v1','--recipe','daily'],'entrypoint':'bin/engine.py via uv Python 3.12 with in-memory sys.setprofile progress logging','time_limit_seconds':7200,'local_only':True,'exit_code':code,'timed_out':state['timed_out'],'elapsed_seconds':elapsed,'last_active_check':state['active'],'last_check_running_seconds':round(time.monotonic()-state['active_started_monotonic'],1),'pack_unchanged':before==after,'changed_pack_paths':sorted(k for k in before.keys()|after.keys() if before.get(k)"'!=after.get(k)),'"'original_qc_checked_at':old_checked,'pack_qc_checked_at_after':json.loads((pack/'qc.json').read_text()).get('checked_at'),'new_qc_reports':new_reports,'new_model_call_rows':new_model_rows,'log':str(log_path)}
with audit_path.open('x') as f: json.dump(audit,f,indent=2); f.write('\\n')
print('EXECUTION_AUDIT: '+str(audit_path),flush=True)
print(json.dumps(audit,indent=2),flush=True)
sys.exit(code if code>=0 else 124)
PY"

> trigger_info

**QC Judge:**

The replacement run is re-transcribing the shipped audio locally. The log records that check as active.


**QC Judge:**

Audio re-transcription has finished. QC is now checking the video format and watermark text locally.


**QC Judge:**

The format and watermark checks remain active. The live log is being saved outside v1.


**QC Judge:**

The format and watermark checks passed. The cut timing checks have flagged a failure; QC is continuing.


**QC Judge:**

Cut timing checks have finished. Caption word accuracy and the independent onset check have failed; QC is now measuring captions in the rendered frames.


**QC Judge:**

The caption frame measurements are still running locally.


**QC Judge:**

QC remains in the caption frame checks. The log retains the active check and its start time.


**QC Judge:**

Three checks have failed so far: cut silence, caption word accuracy and caption onset. The caption frame checks are still running.


**QC Judge:**

The frame checks added failures for caption safe zones, contrast and text overlap. Font size and line count passed. QC is continuing.


**QC Judge:**

Caption text is still being read locally. The final score remains pending.


**QC Judge:**

Caption and hook checks have finished. Audio and truth checks passed. The first-frame and AI-person reviews remain human items; QC is now scanning on-screen text locally.


**QC Judge:**

QC finished in 13 minutes 20 seconds: **FAIL, 43/52 required**. The total is now 52 because first-frame and AI-person review are human items. The pack’s hashes are unchanged; I’m checking the fresh report and after-run status.


> /bin/zsh -lc 'bin/engine cut status --day 1 --lane real-footage'

> /bin/zsh -lc "python3 - <<'PY'
from pathlib import Path
import json
p=Path('assets/renders/qc/day01-v1/qc-rerun-20261120T101511Z.json')
q=json.loads(p.read_text())
print('REPORT_PATH',str(p.absolute()))
print('SUMMARY',json.dumps({k:q.get(k) for k in ['schema','checked_at','sha256','recipe','passed','required_passed','required','seconds','warnings','needs_person']}))
print('UNPASSED_CHECKS',json.dumps([c for c in q['checks'] if not c['pass']]))
print('CONTRAST_COVERAGE',sum(f.get('contrast') is not None for f in q['caption_frames']),len(q['caption_frames']))
print('PRIVACY_EVIDENCE',json.dumps([c for c in q['checks'] if c['id'] in ['hook.first_frame','rules.ai_person','sensitive.jev','sensitive.hits','sensitive.file','sensitive.excerpts','sensitive.human_tick']]))
print('PACK_QC_CHECKED_AT',json.loads(Path('07-outputs/real-footage/day01/v1/qc.json').read_text())['checked_at'])
PY"

**QC Judge:**

**Replacement QC completed: FAIL, 43/52 required.** Exit code **1**; elapsed **13 minutes 20 seconds**. One replacement attempt ran, with no timeout.

The [fresh QC report](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/renders/qc/day01-v1/qc-rerun-20261120T101511Z.json) has `checked_at: 2026-11-20T10:15:11Z`. The finished pack’s original `qc.json` remains unchanged at `09:08:24Z`, recording **44/54**. The new denominator is **52** because first-frame and AI-person judgments are now human checks.

| Failed required check | Measured reason |
|---|---|
| `cuts.silence` | 8/10 cuts in silence |
| `captions.wer` | 5.80%, 4/69 words; limit 2% |
| `captions.onset` | Zero usable onsets; reported median 9900 ms, p95 0 ms |
| `captions.safe_zone` | 19/23 frames inside the band; one missing caption |
| `captions.contrast` | Only 22/23 frames measured; measured minimum 5.09:1 |
| `captions.no_overlap_frames` | 19/22 arrival frames clean |
| `captions.ocr` | 20/23 chunks read back; three contained stray text |
| `hook.day_label` | OCR read `A`, not `DAY 01` |
| `ending.question` | Last-frame OCR did not confirm the ending question |

Warning: `hook.day_label_loose` — no read found the label.

All six person-needed checks remain open:

- `hook.first_frame`: inspect the first frame.
- `rules.other_business`: check Alex’s other business never appears.
- `rules.consent`: record written permissions on the ticket.
- `rules.staged`: check the day log and sequence.
- `rules.ai_person`: inspect the cut for generated people or avatars.
- `sensitive.human_tick`: exact-video approval through the gate ledger.

**No image left the Mac during this attempt.** Both visual judgments explicitly report “not asked: local-only pack”; Jev checked **0 frames**, and **no new `model_call` rows** were recorded. No footage image was opened or attached.

All pack hashes match their pre-run values. No engine, template or script files were edited. Progress logging used an in-memory hook on the same CLI entry point. [Live log](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/renders/qc/day01-v1/qc-attempt2.log) · [Execution audit](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/renders/qc/day01-v1/qc-attempt2-execution.json)

After-run `bin/engine cut status --day 1 --lane real-footage` exited **1** and returned the preserved pack result:

```json
{
  "day": "01",
  "final_absent": false,
  "latest": "v1",
  "manifest_verify": {
    "checked": 23,
    "final_absent": false,
    "missing": [],
    "ok": true,
    "problems": []
  },
  "needs_person": [
    "rules.other_business",
    "rules.consent",
    "rules.staged",
    "sensitive.human_tick"
  ],
  "pack": "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/real-footage/day01/v1",
  "qc_passed": false,
  "required": "44/54"
}
```

**Marketing Chief:**

@QC Judge QC Judge: run QC on Day 1 v2 (ZAB-17, MAUSBOT-JOB-01).
`bin/engine qc run 07-outputs/real-footage/day01/v2 --recipe daily`
Run it once, in the foreground, with a 2-hour timeout (v1's run took about 800 s). This is real footage, local only: open, Read or attach no frame. No post, no send, no card. Send no frames to Jev; confirm there are 0 sent frames and no model_call rows.

Report:
- the exit code, the result file path and pass or fail, with N/M required
- every failed check, with its id and the engine's reason and measured value
- every person check (each needs a human)
- the comparison with v1 (43/52 on the rerun), especially whether the opening-related checks (hook, onset) changed
If ending.question fails, quote what the OCR read and say whether the reason looks like an OCR misread or a real failure.

**QC Judge:**

I’ll run QC once on v2 with the two-hour limit and local-only guard, then compare its results with v1’s 43/52 rerun. I’ll inspect no footage images and make no fixes.


> /bin/zsh -lc "python3 - <<'PY'
from pathlib import Path
import json
p=Path('07-outputs/real-footage/day01/v2')
print('PACK_EXISTS',p.is_dir())
print('FINISHED',(p/'manifest.json').exists())
r=json.loads((p/'redactions.json').read_text())
print('LOCAL_ONLY',r.get('local_only'))
print('SCAN_SUMMARY',json.dumps({k:r.get(k) for k in ['frames','ocr_frames','jev_frames','jev_expected','jev_note','video_sha256']}))
print('STORED_CHECKED_AT',json.loads((p/'qc.json').read_text()).get('checked_at'))
print('PRIOR_RERUNS',[str(x) for x in Path('assets/renders/qc/day01-v2').glob('qc-rerun-*.json')])
print('V2_ATTEMPT_LOG_EXISTS',Path('assets/renders/qc/day01-v2/qc-attempt1.log').exists())
PY
sed -n '490,521p' 03-pipelines/qc/checks.py
sed -n '25,41p' 03-pipelines/cut/jev.py"

> /bin/zsh -lc "python3 -u - <<'PY'
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, signal, subprocess, sys, threading, time
root=Path.cwd()
pack=root/'07-outputs/real-footage/day01/v2'
previous=root/'07-outputs/real-footage/day01/v1'
work=root/'assets/renders/qc/day01-v2'
log_path=work/'qc-attempt1.log'
audit_path=work/'qc-attempt1-execution.json'
if log_path.exists() or audit_path.exists(): raise SystemExit('V2 QC attempt evidence already exists; refusing another attempt.')
assert json.loads((pack/'redactions.json').read_text()).get('local_only') is True
work.mkdir(parents=True,exist_ok=True)
def hashes(folder):
 return {str(p.relative_to(folder)):hashlib.file_digest(p.open('rb'),'sha256').hexdigest() for p in sorted(folder.rglob('*')) if p.is_file()}
before=hashes(pack)
v1_before=hashes(previous)
old_checked=json.loads((pack/'qc.json').read_text()).get('checked_at')
prior_reports={str(p.absolute()) for p in work.glob('qc-rerun-*.json')}
run_logs={p:p.stat().st_size for p in (root/'data').rglob('runs.jsonl') if p.is_file()}
bootstrap=r'''
import json, runpy, sys, time
from datetime import datetime, timezone
from pathlib import Path
tracked={'qc.runner':{'qc_pack','final_transcript','confirm_banned_frames'},'qc.checks':{'container','cuts','captions','hook_and_ending','first_frame_checks','audio','truth','rules','sensitive','contrast_check','font_check','caption_ocr_check'},'hg7':{'ocr_gate'},'cut.jev':{'ask'}}
stack=[]
def progress(event,label):
 active=stack[-1] if stack else (None,'engine CLI',time.monotonic())
 print('[qc-progress] '+json.dumps({'at':datetime.now(timezone.utc).isoformat(),'event':event,'check':label,'active':active[1],'active_started_monotonic':active[2]}),flush=True)
def profile(frame,event,arg):
 if event not in ('call','return'): return
 mod=frame.f_globals.get('__name__','')
 name=frame.f_code.co_name
 if event=='call' and mod=='qc.checks' and name=='chk':
  print('[qc-measured] '+str(frame.f_locals.get('cid','unknown'))+' pass='+str(bool(frame.f_locals.get('ok'))),flush=True)
  return
 if name not in tracked.get(mod,()): return
 label=mod+'.'+name
 if event=='call':
  stack.append((frame,label,time.monotonic()))
  progress('START',label)
 else:
  if stack and stack[-1][0] is frame: stack.pop()
  progress('END',label)
sys.setprofile(profile)
entry=Path.cwd()/'bin/engine.py'
sys.argv=[str(entry),'qc','run','07-outputs/real-footage/day01/v2','--recipe','daily']
try: runpy.run_path(str(entry),run_name='__main__')
finally: sys.setprofile(None)
'''
env=os.environ.copy()
env.update({'ZS_CUT_LOCAL_ONLY':'1','PYTHONUNBUFFERED':'1'})
cmd=['uv','run','--no-project','--python','3.12','--quiet','python','-u','-X','utf8','-c',bootstrap]
started_at=datetime.now(timezone.utc).isoformat()
start=time.monotonic()
state={'active':'engine startup','active_started_monotonic':start,'timed_out':False,'jev_ask_calls':0}
lock=threading.Lock()
with log_path.open('x',buffering=1) as log:
 def emit(line):
  with lock:
   log.write(line+'\\n'); log.flush(); print(line,flush=True)
 emit('version: qc-inspector-v1.1.0 (2026-11-19)')
 emit('COMMAND: bin/engine qc run 07-outputs/real-footage/day01/v2 --recipe daily')
 emit('ENTRYPOINT: bin/engine.py via the same uv Python 3.12 runtime; in-memory call logging only, no source edits')
 emit('ENV: ZS_CUT_LOCAL_ONLY=1 PYTHONUNBUFFERED=1')
 emit('STARTED_AT: '+started_at)
 emit('TIME_LIMIT_SECONDS: 7200')
 proc=subprocess.Popen(cmd,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1,start_new_session=True)
 emit('OWN_PROCESS_ID: '+str(proc.pid))
 def deadline():
  if proc.poll() is not None: return
  state['timed_out']=True
  emit(f'TIMEOUT elapsed_seconds={time.monotonic()-start:.1f} last_check={state[\"active\"]} check_running_seconds={time.monotonic()-state[\"active_started_monotonic\"]:.1f}')
  try: os.killpg(proc.pid,signal.SIGKILL)
  except ProcessLookupError: pass
 timer=threading.Timer(7200,deadline); timer.daemon=True; timer.start()
 try:
  for raw in proc.stdout:
   line=raw.rstrip('\\n')
   if line.startswith('[qc-progress] '):
    event=json.loads(line[len('[qc-progress] '):])
    state['active']=event['active']; state['active_started_monotonic']=event['active_started_monotonic']
    if event['event']=='START' and event['check']=='cut.jev.ask': state['jev_ask_calls']+=1
   emit(line)
  code=proc.wait()
 finally: timer.cancel()
 elapsed=round(time.monotonic()-start,1)
 emit(f'EXIT_CODE: {code} TIMED_OUT: {state[\"timed_out\"]} ELAPSED_SECONDS: {elapsed} LAST_ACTIVE_CHECK: {state[\"active\"]} JEV_ASK_CALLS: {state[\"jev_ask_calls\"]}')
after=hashes(pack)
new_reports=sorted({str(p.absolute()) for p in work.glob('qc-rerun-*.json')}-prior_reports)
new_model_rows=[]
for path in set(run_logs)|{p for p in (root/'data').rglob('runs.jsonl') if p.is_file()}:
 if not path.exists(): continue
 with path.open('rb') as f:
  f.seek(run_logs.get(path,0))
  for line in f:
   try: row=json.loads(line)
   except (ValueError,UnicodeError): continue
   if row.get('event')=='model_call': new_model_rows.append({k:row[k] for k in ['started_at','pipeline','step','hosts','models','status','run_id'] if k in row})
audit={'role_version':'version: qc-inspector-v1.1.0 (2026-11-19)','started_at':started_at,'command':['bin/engine','qc','run','07-outputs/real-footage/day01/v2','--recipe','daily'],'entrypoint':'bin/engine.py via uv Python 3.12 with in-memory sys.setprofile progress logging','time_limit_seconds':7200,'local_only':True,'exit_code':code,'timed_out':state['timed_out'],'elapsed_seconds':elapsed,'last_active_check':state['active'],'pack_unchanged':before==after,'v1_pack_unchanged':v1_before==hashes(previous),'changed_pack_paths':sorted(k for k in before.keys()|after.keys() if before.get(k)"'!=after.get(k)),'"'original_qc_checked_at':old_checked,'pack_qc_checked_at_after':json.loads((pack/'qc.json').read_text()).get('checked_at'),'new_qc_reports':new_reports,'jev_ask_calls':state['jev_ask_calls'],'new_model_call_rows':new_model_rows,'log':str(log_path)}
with audit_path.open('x') as f: json.dump(audit,f,indent=2); f.write('\\n')
print('EXECUTION_AUDIT: '+str(audit_path),flush=True)
print(json.dumps(audit,indent=2),flush=True)
sys.exit(code if code>=0 else 124)
PY"

**QC Judge:**

V2 passed the format and watermark checks. Caption onset still fails, and QC has also flagged visual-change rhythm. The caption frame checks are running next.


> trigger_info

> /bin/zsh -lc "sed -n '541,559p' 03-pipelines/qc/checks.py"

**QC Judge:**

Hook visibility and first-word timing passed, while the day label still failed. Audio and truth checks passed. QC is finishing the on-screen text scan; first-frame and AI-person review remain human items.


> /bin/zsh -lc "uv run --no-project --python 3.12 --quiet python -X utf8 - <<'PY'
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path('03-pipelines').resolve()))
from qc import checks
from cut.common import duration
base=Path('assets/renders/qc')
p1=base/'day01-v1/qc-rerun-20261120T101511Z.json'
p2=base/'day01-v2/qc-rerun-20261120T105240Z.json'
v1=json.loads(p1.read_text()); v2=json.loads(p2.read_text())
a={c['id']:c for c in v1['checks']}; b={c['id']:c for c in v2['checks']}
print('RESULT_PATH',str(p2.absolute()))
print('SUMMARY',json.dumps({k:v2[k] for k in ['checked_at','passed','required_passed','required','seconds','warnings','needs_person','sha256']}))
print('FAILED_REQUIRED',json.dumps([c for c in v2['checks'] if c['level']=='required' and not c['pass']]))
print('WARNINGS',json.dumps([c for c in v2['checks'] if c['level']=='warn' and not c['pass']]))
print('HUMAN_CHECKS',json.dumps([c for c in v2['checks'] if c['level']=='human']))
print('CONTRAST_COVERAGE',sum(f.get('contrast') is not None for f in v2['caption_frames']),len(v2['caption_frames']))
print('REQUIRED_PASS_CHANGES',json.dumps([{'id':k,'v1':a[k],'v2':b[k]} for k in a.keys()&b.keys() if a[k]['level']=='required' and b[k]['level']=='required' and a[k]['pass']"'!=b[k]['"'pass']]))
opening_ids=['hook.words','hook.visible','hook.first_word','hook.day_label','hook.first_frame_content','hook.first_frame','captions.onset','captions.offset','rhythm.visual','captions.ocr']
print('V1_V2_COMPARISON',json.dumps({k:{'v1':{field:a[k][field] for field in ['pass','level','value','limit']},'v2':{field:b[k][field] for field in ['pass','level','value','limit']}} for k in opening_ids}))
e=b['ending.question']
print('ENDING_EVIDENCE',json.dumps({'ocr':e['value'],'expected':e['limit'],'ocr_similarity':checks._fuzzy(e['value'],e['limit']),'required_similarity':0.7,'expected_ends_question_mark':e['limit'].endswith('?'),'ocr_sample_seconds':round(max(0,duration(Path('07-outputs/real-footage/day01/v2/final-9x16.mp4'))-0.15),3)}))
print('PRIVACY_CHECKS',json.dumps([c for c in v2['checks'] if c['id'] in ['hook.first_frame','rules.ai_person','sensitive.hits','sensitive.jev','sensitive.excerpts','sensitive.file']]))
PY"

**QC Judge:**

**V2 FAIL: 42/52 required.** Exit code **1**; completed in **151 seconds**, without timing out.

[Fresh QC result](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/renders/qc/day01-v2/qc-rerun-20261120T105240Z.json), checked at `2026-11-20T10:52:40Z`.

| Failed check | Engine measurement and reason |
|---|---|
| `cuts.silence` | Only 8/10 cuts in silence |
| `rhythm.visual` | Still stretch **4.17 s**; maximum **4.0 s** |
| `captions.wer` | **5.80%**, 4/69 words; maximum **2%** |
| `captions.onset` | **0 measurable onsets**; reports median 9900 ms, p95 0 ms |
| `captions.safe_zone` | **19/23** frames inside the band; one missing caption at **15.158 s** |
| `captions.contrast` | Only **22/23** frames measured; measured minimum **5.09:1** |
| `captions.no_overlap_frames` | **19/22** arrival frames clean |
| `captions.ocr` | **19/23** chunks read back; **4** with stray text |
| `hook.day_label` | OCR: `A \| A \| A \| A`; expected `DAY 01` |
| `ending.question` | Expected ending text does not end with `?`; details below |

Warning: `hook.day_label_loose` — no OCR read found the label.

Compared with **v1’s 43/52**, the first spoken word improved from **0.36 s to 0.26 s**. Hook visibility still passes; the day label and independent onset check still fail. **`rhythm.visual` is the only newly failing required check**, dropping the score by one. Caption OCR also worsened from 20/23 chunks and three stray-text hits to 19/23 and four.

For `ending.question`, OCR read:

> ~ VAN T Ul You want to direct our social aA,

Despite that noisy read, its similarity score **0.7033 passes the 0.70 threshold**. The failure comes from the ending-text rule: the expected string is `You want to direct our social media campaign? Yeah.`, which ends with a period. **This is a confirmed text-rule failure.** The card’s visual correctness remains unverified; Devin can inspect **26.697 s**.

Each human check remains open:

- `hook.first_frame`: inspect the first frame; automatic judgment skipped for local-only footage.
- `rules.other_business`: check that Alex’s other business never appears.
- `rules.consent`: written permissions are not recorded.
- `rules.staged`: a person must trace the day log, despite 7/7 evidence references.
- `rules.ai_person`: inspect the cut for generated people or avatars; automatic judgment skipped.
- `sensitive.human_tick`: exact-video privacy approval is absent from the gate ledger.

**Privacy verified for this run: 0 Jev calls, 0 sent frames, 0 new `model_call` rows.** No footage image was opened or attached. Both v1 and v2 retain their original file hashes; no fixes were applied.

[Execution audit](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/renders/qc/day01-v2/qc-attempt1-execution.json) · [Live log](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/renders/qc/day01-v2/qc-attempt1.log)
