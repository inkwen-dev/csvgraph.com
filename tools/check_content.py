"""Check links, paired languages, derived data and independently known results."""
from pathlib import Path
import argparse
import hashlib
import json
import math
import re
from build_resources import build
ROOT=Path(__file__).resolve().parents[1]

def pairs():
    result=[]
    for en in sorted((ROOT/'docs/en').rglob('*.md')):
        rel=en.relative_to(ROOT/'docs/en')
        result.append((en,ROOT/'docs/zh-CN'/rel))
    result += [(ROOT/'README.md',ROOT/'README.zh-CN.md'),(ROOT/'CONTRIBUTING.md',ROOT/'CONTRIBUTING.zh-CN.md'),(ROOT/'MAINTAINING.md',ROOT/'MAINTAINING.zh-CN.md')]
    return result

def main(update=False):
    errors=[];ledger=[]
    for en,zh in pairs():
        for p in [en,zh]:
            if not p.is_file():errors.append('Missing language page: '+str(p))
        if en.is_file() and zh.is_file():
            ledger.append({'en':en.relative_to(ROOT).as_posix(),'zh-CN':zh.relative_to(ROOT).as_posix(),
                           'enSha256':hashlib.sha256(en.read_bytes()).hexdigest(),'zhSha256':hashlib.sha256(zh.read_bytes()).hexdigest(),
                           'review':'AI correspondence and facts checked; owner approval pending'})
    ledger_path=ROOT/'i18n/content-status.json'
    if update:ledger_path.write_text(json.dumps({'content':ledger},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    elif json.loads(ledger_path.read_text(encoding='utf8'))['content']!=ledger:errors.append('Translation revision ledger is stale')
    for p in ROOT.rglob('*.md'):
        text=p.read_text(encoding='utf8')
        for url in re.findall(r'\]\(([^)]+)\)',text):
            if url.startswith(('https://','http://','mailto:')):continue
            name,_,anchor=url.partition('#');target=(p.parent/name).resolve() if name else p
            if not target.exists():errors.append(f'Broken link: {p.relative_to(ROOT)} -> {url}')
            elif anchor and target.suffix=='.md':
                headings=re.findall(r'^#{1,6}\s+(.+)$',target.read_text(encoding='utf8'),re.M)
                ids=[re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in headings]
                if anchor not in ids:errors.append(f'Broken anchor: {p.relative_to(ROOT)} -> {url}')
        for pattern in [r'gh[pousr]_[A-Za-z0-9]{20,}',r'github_pat_[A-Za-z0-9_]+',r'-----BEGIN [A-Z ]*PRIVATE KEY-----',r'[A-Z]:[/\\]Users[/\\]',r'GeFeiSites']:
            if re.search(pattern,text):errors.append('Review public text: '+str(p.relative_to(ROOT)))
    for p in ROOT.rglob('*'):
        if not p.is_file() or '.git' in p.relative_to(ROOT).parts or p.suffix not in ['.json','.py','.txt','.csv','.tsv','.svg']:
            continue
        text=p.read_text(encoding='utf-8-sig')
        for pattern in [r'gh[pousr]_[A-Za-z0-9]{20,}',r'github_pat_[A-Za-z0-9_]+',r'-----BEGIN [A-Z ]*PRIVATE KEY-----',r'[A-Z]:[/\\]Users[/\\]']:
            if re.search(pattern,text):errors.append('Sensitive material: '+p.relative_to(ROOT).as_posix())
    build(check=True)
    # Answers remain authored independently; recalculate from inputs to check them.
    scenarios=0
    for folder in (ROOT/'datasets/practice').iterdir():
        data=json.loads((folder/'场景目录.json').read_text(encoding='utf8'))
        for s in data['scenarios']:
            scenarios+=1;expected=s.get('expected',{});rows=s.get('data',[]);headers=s.get('headers',[])
            if not isinstance(expected,dict):continue
            if 'rows' in expected and 'data' in s and len(rows)!=expected['rows']:errors.append('Row count: '+s['id'])
            totals=expected.get('totals',{})
            for col,total in (totals.items() if isinstance(totals,dict) else []):
                actual=sum(row[headers.index(col)] for row in rows if isinstance(row[headers.index(col)],(int,float)))
                if not math.isclose(actual,total,abs_tol=1e-8):errors.append('Total: '+s['id']+':'+col)
            if data['chart']=='pie' and not math.isclose(sum(row[1] for row in rows),expected['total'],abs_tol=1e-8):errors.append('Pie total: '+s['id'])
            if data['chart']=='scatter':
                count=sum(isinstance(row[0],(int,float)) and isinstance(row[1],(int,float)) for row in rows)
                if count!=expected['validPoints']:errors.append('Point count: '+s['id'])
            if data['chart']=='histogram':
                values=[row[0] for row in rows if isinstance(row[0],(int,float))]
                if len(values)!=expected['validPoints'] or min(values)!=expected['minimum'] or max(values)!=expected['maximum']:errors.append('Histogram bounds: '+s['id'])
    if errors:raise SystemExit('\n'.join(errors))
    print('PASS content:',len(ledger),'language pairs;',scenarios,'scenario oracles; local links and revisions')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--update-ledger',action='store_true')
    main(parser.parse_args().update_ledger)
