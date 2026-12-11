"""Build CSV/TSV and catalogs from the editable Excel workbooks. No network or publishing."""
from pathlib import Path
import argparse
import csv
import io
import json
import re
import openpyxl

ROOT = Path(__file__).resolve().parents[1]

def starter_rows(spec):
    if isinstance(spec,list):return spec
    source=(ROOT/spec['source']).resolve()
    if not source.is_relative_to(ROOT/'datasets'):raise ValueError('Invalid starter data source')
    with source.open(encoding='utf-8-sig',newline='') as stream:rows=list(csv.reader(stream))
    return rows[:spec['rows']] if 'rows' in spec else rows

def encoded_table(rows, delimiter):
    stream = io.StringIO(newline='')
    csv.writer(stream, delimiter=delimiter, lineterminator='\n', quoting=csv.QUOTE_ALL if delimiter == '\t' and len(rows[0]) == 1 else csv.QUOTE_MINIMAL).writerows(rows)
    return stream.getvalue()

def build(check=False):
    expected = json.loads((ROOT / 'datasets/expectations.json').read_text(encoding='utf8'))
    outputs = {}
    browse = []
    for chart, spec in expected['charts'].items():
        folder = ROOT / 'datasets/practice' / chart
        book = openpyxl.load_workbook(folder / '业务场景.xlsx', read_only=True, data_only=True)
        scenarios = []
        try:
            for meta in spec['scenarios']:
                source=meta.get('_source',{'hasHeader':True,'rowCount':None,'emitData':True,'emptyStringCells':[]})
                sheet = book[meta['sheet']]
                rows = [list(row) for row in sheet.iter_rows(values_only=True)]
                if source['rowCount'] is not None:
                    rows=rows[:source['rowCount']+(1 if source['hasHeader'] else 0)]
                else:
                    while rows and all(v is None for v in rows[-1]): rows.pop()
                headers,data=(rows[0],rows[1:]) if source['hasHeader'] else (meta.get('headers',[]),rows)
                if 'headers' in meta and headers != meta['headers']: raise ValueError('Unexpected headers: ' + meta['id'])
                for ri,ci in source.get('emptyStringCells',[]):data[ri][ci]=''
                file_rows=[headers,*data] if source['hasHeader'] else data
                for ext, delim in [('csv', ','), ('tsv', '\t')]:
                    outputs[folder / meta[ext]] = encoded_table(file_rows, delim)
                scenario={k:v for k,v in meta.items() if not k.startswith('_')}
                if source['emitData']:scenario['data']=data
                scenarios.append(scenario)
                browse.append({k: v for k, v in scenario.items() if k not in ['data', 'checks'] } | {'chart': chart, 'headers':headers, 'rowCount':len(data),'hasHeader':source['hasHeader'],'directory': f'datasets/practice/{chart}', 'synthetic': True, 'license': 'CC-BY-4.0'})
        finally:
            book.close()
        outputs[folder / '场景目录.json'] = json.dumps({'chart': chart, 'family': spec['family'], 'scenarios': scenarios}, ensure_ascii=False, indent=2) + '\n'
    outputs[ROOT / 'datasets/catalog.json'] = json.dumps({'schemaVersion': 2, 'generatedFrom': 'Editable workbooks plus datasets/expectations.json', 'datasets': browse}, ensure_ascii=False, indent=2) + '\n'
    starters = {k:starter_rows(v) for k,v in json.loads((ROOT / 'datasets/starters.json').read_text(encoding='utf8')).items()}
    for name, values in starters.items():
        outputs[ROOT / f'datasets/quick-start/{name}.csv'] = encoded_table(values, ',')
    # Examples embedded in tutorials are generated views of the same small tables.
    for page in (ROOT/'docs').rglob('*.md'):
        text=page.read_text(encoding='utf8')
        def snippet(match):
            kind,name=match.group(1),match.group(2)
            rows=starters[name]
            if kind=='csv': body='```csv\n'+encoded_table(rows,',').rstrip()+'\n```'
            else: body='| '+' | '.join(map(str,rows[0]))+' |\n| '+' | '.join('---' for _ in rows[0])+' |\n'+'\n'.join('| '+' | '.join(map(str,row))+' |' for row in rows[1:])
            return f'<!-- data:{kind}:{name}:start -->\n{body}\n<!-- data:{kind}:{name}:end -->'
        rendered=re.sub(r'<!-- data:(table|csv):([a-z-]+):start -->[\s\S]*?<!-- data:\1:\2:end -->',snippet,text)
        if rendered!=text:outputs[page]=rendered
    stale = []
    for path, text in outputs.items():
        if check:
            if not path.exists() or path.read_text(encoding='utf-8-sig') != text: stale.append(path.relative_to(ROOT).as_posix())
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding='utf8', newline='')
    if stale: raise SystemExit('Generated files differ: ' + ', '.join(stale))
    print(('Checked' if check else 'Built'), len(outputs), 'generated resources')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    build(parser.parse_args().check)
