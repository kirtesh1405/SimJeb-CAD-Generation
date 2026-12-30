import csv,json
from pathlib import Path
from collections import Counter
from dash import html as H,dcc
from viewer import VIEWS,V3
ROOT=Path(__file__).resolve().parent

def load():
 with (V3/'scores.csv').open(encoding='utf8') as file: rows=list(csv.DictReader(file))
 for r in rows:
  for k in r:
   if k.startswith('pc') or k=='volume':r[k]=float(r[k])
 assert len({r['id'] for r in rows})==1821
 return dict(rows=rows,variance=json.loads((V3/'variance.json').read_text()))
data=load()
sources={s:f'{s} ({n})' for s,n in Counter(r['source'] for r in data['rows']).most_common()}
cats={'all':'All families',**{k:k.title() for k in sorted({r['category'] for r in data['rows']})}}
keys={'source':'Dataset','category':'Family'}
fits={'1821':'All designs (1,821)','1581':'Original + V3 (1,581)','381':'Original only (381)','501':'Original + V2 (501)','621':'Original + V1 + V2 (621)'}
parts={r['id']:r['id']+'  /  '+r['title'] for r in data['rows']}
start='V3_arch_001'
metrics=['volume','pc1','pc2','pc3']
def drop(id,options,value):
 return dcc.Dropdown(id=id,options=options,value=value,clearable=False,searchable=id=='part')
def field(label,control):
 return H.Div([H.Span(label,className='caption'),control],className='field')
def graph(id):
 return dcc.Graph(id=id,className=id,style={'height':'clamp(440px,59vh,730px)' if id=='graph' else 'clamp(245px,32vh,460px)'},config={'displaylogo':False,'scrollZoom':True,'displayModeBar':'hover'},responsive="auto")
layout=H.Main([
 H.Header([H.Div([H.Small('SIMJEB   /   GEOMETRY LAB'),H.H1('Bracket shape explorer')]),
           H.Div([H.Small('Six families'),H.H2('1,821 brackets')])]),
 H.Div([field('Show datasets',dcc.Checklist(id='sources',options=sources,value=list(sources),inline=True,className='check')),
        field('Family',drop('cat',cats,'all')),field('Color by',drop('key',keys,'source')),field('Fit PCA on',drop('fit',fits,'1821'))],className='filters'),
 H.Div([
 H.Section([H.Div([H.H2('3D PCA map'),H.Span(id='count')],className='row'),
            H.P('Click a point to inspect its geometry. Drag to rotate and scroll to zoom.',className='hint'),
            graph('graph'),H.Div(id='status'),H.Div([H.Div([H.Span(k,className='caption'),H.B(id=k)]) for k in metrics],className='metrics'),
            H.P('PC scores use the selected basis. Filters change visibility only. Families are design labels.',className='hint')],className='card chart'),
 H.Section([field('Find a bracket by ID or name',drop('part',parts,start)),
            H.Div([H.H2(id='title'),H.Small(id='meta')],className='row'),
            dcc.RadioItems(id='view',options=VIEWS,value='iso',inline=True,className='preset'),
            dcc.Loading(graph('model'),type='dot',delay_show=250),
            H.Div(id='downloads',className='row links'),
            H.Div([H.H2(id='sketchlabel'),H.A('Enlarge',id='enlarge',target='_blank')],className='row'),
            H.Img(id='preview',alt='Source drawing or reference view'),
            H.P(id='process',className='hint')],className='card detail')
 ],className='layout'),
 H.Footer('64³ signed distance fields on a common 3.773 mm grid. The part viewer displays the mesh at its original proportions. Geometry previews do not establish structural performance.')
])
