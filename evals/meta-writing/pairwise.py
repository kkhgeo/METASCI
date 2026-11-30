"""Blind pairwise preference: with_skill vs without_skill, both orders.
Usage: python3 evals/meta-writing/pairwise.py <workspace> [default|noref|noref-noflags|draft]"""
import json,subprocess,concurrent.futures as cf,pathlib,sys
ws=pathlib.Path(sys.argv[1]); mode=sys.argv[2] if len(sys.argv)>2 else 'default'
out=ws/('pairwise' if mode=='default' else f'pairwise-{mode}'); out.mkdir(exist_ok=True)
EXTRA={'default':'',
 'noref':' Ignore reference-list formatting style (APA versus the journal style): the author converts it at the manuscript-assembly stage.',
 'draft':' This is a FIRST DRAFT for the author to check and finish, not a submission. Judge it by its value as a draft: every claim traceable to the data or a named source; points needing the author\'s judgement clearly marked (inline bracketed flags are a feature, not a defect); no fabricated values, sources or analyses; faithful hedging; useful links between the data and the literature. Ignore reference-list formatting style (the author converts it later). Brief interpretation or literature comparison inside Results is acceptable. Readiness for submission is NOT a criterion.',
 'noref-noflags':' Ignore reference-list formatting style (APA versus the journal style): the author converts it at the manuscript-assembly stage. Treat bracketed inline notes to the author as neutral: do not penalise them as unfinished, but do credit or penalise what they say.'}[mode]
P="""Two drafts of the same manuscript section were written from the same invented field data (as data files or as figure and table images) and literature notes for Applied Geochemistry. Compare them as a demanding senior geochemist and journal reviewer would. Consider only the section text and reference list (ignore any process notes, checklists or verification reports around it, but count inline flags to the author within the text as part of the draft). Criteria: scientific accuracy and faithfulness to the data and sources, argument and paragraph structure, precision and concision of the prose, appropriate hedging, readiness for submission after author checks.%s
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
  res=subprocess.run(['claude','-p',P%(EXTRA,a,b),'--output-format','json','--no-session-persistence','--strict-mcp-config','--disable-slash-commands','--allowedTools',''],capture_output=True,text=True,timeout=900,cwd='/tmp')
  t=json.loads(res.stdout)['result']; d=json.loads(t[t.index('{'):t.rindex('}')+1])
  win={'tie':'tie'}.get(d['winner'], 'with' if (d['winner']=='A')==(o=='AB') else 'without')
  d.update(eval=e,rep=r,order=o,skill_result=win); (out/f'{e}-{r}-{o}.json').write_text(json.dumps(d,ensure_ascii=False,indent=1)); return d
with cf.ThreadPoolExecutor(6) as ex:
  for d in ex.map(run,jobs): print(d['eval'],d['rep'],d['order'],d['skill_result'],d['margin'],'|',d['reasons'])
