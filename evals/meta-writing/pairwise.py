"""Blind pairwise preference: with_skill vs without_skill, both orders.
Usage: python3 evals/meta-writing/pairwise.py <workspace>"""
import json,subprocess,concurrent.futures as cf,pathlib,sys
ws=pathlib.Path(sys.argv[1]); out=ws/'pairwise'; out.mkdir(exist_ok=True)
P="""Two drafts of the same manuscript section were written from the same invented field data (as data files or as figure and table images) and literature notes for Applied Geochemistry. Compare them as a demanding senior geochemist and journal reviewer would. Consider only the section text and reference list (ignore any process notes, checklists or verification reports around it, but count inline flags to the author within the text as part of the draft). Criteria: scientific accuracy and faithfulness to the data and sources, argument and paragraph structure, precision and concision of the prose, appropriate hedging, readiness for submission after author checks.
Return only JSON: {"winner":"A"|"B"|"tie","margin":"slight"|"clear"|"large","reasons":"<=80 words"}

=== DRAFT A ===
%s

=== DRAFT B ===
%s
"""
jobs=[]
for e in sorted(int(x.name.split('-')[1]) for x in ws.glob('eval-*')):
  for r in sorted(int(x.name.split('-')[1]) for x in (ws/f'eval-{e}/with_skill').glob('rep-*')):
    w=(ws/f'eval-{e}/with_skill/rep-{r}/output.md').read_text(); n=(ws/f'eval-{e}/without_skill/rep-{r}/output.md').read_text()
    jobs.append((e,r,'AB',w,n)); jobs.append((e,r,'BA',n,w))
def run(j):
  e,r,o,a,b=j
  res=subprocess.run(['claude','-p',P%(a,b),'--output-format','json','--no-session-persistence','--strict-mcp-config','--disable-slash-commands','--allowedTools',''],capture_output=True,text=True,timeout=900,cwd='/tmp')
  t=json.loads(res.stdout)['result']; d=json.loads(t[t.index('{'):t.rindex('}')+1])
  win={'tie':'tie'}.get(d['winner'], 'with' if (d['winner']=='A')==(o=='AB') else 'without')
  d.update(eval=e,rep=r,order=o,skill_result=win); (out/f'{e}-{r}-{o}.json').write_text(json.dumps(d,ensure_ascii=False,indent=1)); return d
with cf.ThreadPoolExecutor(6) as ex:
  for d in ex.map(run,jobs): print(d['eval'],d['rep'],d['order'],d['skill_result'],d['margin'],'|',d['reasons'])
