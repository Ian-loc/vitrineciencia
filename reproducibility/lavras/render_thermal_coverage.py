#!/usr/bin/env python3
"""Render the Atlas chart from aggregate observed counts; optional QA CSV cross-check.
Python 3.10+ (standard library only). No Earth Engine calls or synthetic data.
"""
import argparse,csv,hashlib,json
from collections import defaultdict,Counter
from pathlib import Path
from xml.sax.saxutils import escape

def read_counts(path):
    with open(path,encoding='utf-8',newline='') as f:
        rows=list(csv.DictReader(f))
    result={int(r['paired_years']):int(r['candidate_count']) for r in rows}
    if len(rows)!=10 or set(result)!=set(range(10)) or min(result.values())<0 or sum(result.values())==0:raise ValueError('Invalid counts')
    return result

def recalculate(path):
    windows=defaultdict(dict)
    with open(path,encoding='utf-8',newline='') as f:
        for row in csv.DictReader(f):
            key=(int(row['year']),row['season']); i=int(row['candidate_id']); v=float(row['valid_fraction'])
            if key in windows[i] or not 0<=v<=1:raise ValueError('Duplicate or invalid observation')
            windows[i][key]=v
    expected={(y,s) for y in range(2018,2027) for s in ('dry','wet')}
    if len(windows)!=2127 or any(set(v)!=expected for v in windows.values()):raise ValueError('Incomplete frame')
    counts=Counter(sum(min(v[y,'dry'],v[y,'wet'])>=.8 for y in range(2018,2027)) for v in windows.values())
    return {i:counts[i] for i in range(10)}

def pt(n):return f'{n:,}'.replace(',','.')
def pct(n):return f'{n:.1f}'.replace('.',',')+'%'
def render(counts):
    n=sum(counts.values()); ok=sum(counts[k] for k in range(7,10)); rate=ok/n
    lines=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="555" viewBox="0 0 1120 555" role="img" aria-labelledby="title desc">',f'<title id="title">Disponibilidade térmica em Lavras, 2018–2026</title><desc id="desc">{pt(ok)} de {pt(n)} candidatos cumprem o critério. Distribuição de anos com ambas as estações válidas: '+escape('; '.join(f'{i} anos: {pt(v)}' for i,v in counts.items()))+'. Zero pares válidos não significa ausência de observações.</desc>','<rect width="1120" height="555" rx="10" fill="#101716"/>','<g fill="none" stroke="#4b6855" stroke-width="1"><path d="M22 57V22H57 M1063 22H1098V57 M22 498V533H57 M1063 533H1098V498"/><path d="M50 104H1070 M430 138V461 M50 480H1070" stroke-opacity=".7"/></g>','<g font-family="DejaVu Sans,Arial,sans-serif">']
    def t(x,y,s,size=18,fill='#f2f1e7',weight=400,anchor='start'):
        lines.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>')
    t(50,52,'LAVRAS  /  DISPONIBILIDADE DE OBSERVAÇÕES',15,'#91bc80',600);t(50,85,'Quantas áreas permitem comparar anos?',28,weight=700)
    t(50,157,'CANDIDATOS ELEGÍVEIS',15,'#c0cec3',600);t(45,245,pct(rate*100),80,'#b0d296',700);t(50,285,f'{pt(ok)} de {pt(n)} áreas',24,weight=600)
    # Exact area-proportional strip; never inflate small categories.
    lines.append('<rect x="50" y="312" width="332" height="12" rx="2" fill="#586763"/>');lines.append(f'<rect x="50" y="312" width="{332*rate:.6f}" height="12" rx="2" fill="#91bc80"/>')
    t(50,359,'≥ 7 anos com as duas estações',17);t(50,385,'≥ 80% de cobertura válida por estação',16,'#c0cec3');t(50,410,'≥ 2 observações claras por célula',15,'#c0cec3');t(50,440,'0 pares não significa zero observações.',14,'#c0cec3')
    t(462,154,'Anos com as duas estações válidas',22,weight=600);t(462,181,'Número de áreas candidatas',15,'#c0cec3')
    # show all bins, including zeros; linear scale from 0 to n rounded up to 500.
    maxv=((max(counts.values())+499)//500)*500; x0=513; w=480
    for x in range(0,maxv+1,500):
        xx=x0+x/maxv*w;lines.append(f'<path d="M{xx:.3f} 207V447" stroke="#4b6855" stroke-width="1" stroke-opacity=".6"/>');t(xx,466,pt(x),12,'#c0cec3',anchor='middle')
    for i in range(10):
        y=212+i*23; v=counts[i]; t(493,y+11,str(i),13,'#c0cec3',anchor='end'); col='#91bc80' if i>=7 else '#e8b267'
        if v:lines.append(f'<rect x="{x0}" y="{y}" width="{v/maxv*w:.6f}" height="12" rx="1" fill="{col}"/>')
        t(x0+v/maxv*w+9,y+11,pt(v),13,'#f2f1e7',600)
    t(50,513,f'Landsat 8/9  ·  2018–2026  ·  {pt(n*18)} registros área–ano–estação',15,'#c0cec3');t(1070,513,'Triagem, não resultado ecológico',14,'#e8b267',600,anchor='end');lines.append('</g></svg>');return '\n'.join(lines)+'\n'

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('counts',type=Path);p.add_argument('output',type=Path);p.add_argument('--qa-csv',type=Path);a=p.parse_args();c=read_counts(a.counts)
    if a.qa_csv and recalculate(a.qa_csv)!=c:raise ValueError('Counts do not match source QA')
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(render(c),encoding='utf-8');print(json.dumps({'count':sum(c.values()),'eligible':sum(c[k] for k in range(7,10)),'sha256':hashlib.sha256(a.output.read_bytes()).hexdigest()},ensure_ascii=False))
if __name__=='__main__':main()
