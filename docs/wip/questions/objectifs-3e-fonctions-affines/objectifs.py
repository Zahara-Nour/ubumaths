# Étape 4 : écrit le fichier des objectifs depuis les paquets du journal. À lancer depuis la racine du worktree :
#   python3 docs/wip/questions/objectifs-3e-fonctions-affines/objectifs.py scripts/objectifs/chapitres/3-fonctions-affines.json
import re,json,glob,sys
# Séries retirées (étape 5) : accord de David le 2027-01-01
SERIES=[
    dict(id='f1b57bb8-221b-4a75-8e28-171bef2cd911',titre="3e · Expression d'une fonction affine · Applications"),
    dict(id='4a8d0a7b-d816-49c1-9a05-e76a7a535f62',titre="3e · Expression d'une fonction affine · Problèmes"),
    dict(id='5c873085-3f1a-45ad-a446-5eccdee6e9f5',titre="3e · Droite d'une fonction affine · Applications"),
    dict(id='f9eab6c0-77f4-4b06-9877-ba2afbc6aeba',titre='3e · Coefficients lus sur la droite · Applications'),
    dict(id='44601a7c-411d-4fa9-a92b-f311a9d8d98d',titre='3e · Coefficients lus sur la droite · Problèmes'),
]
J=open('docs/archive/wip/objectifs-3e-fonctions-affines-progress.md').read()
ex={}
for l in open('docs/wip/questions/objectifs-3e-fonctions-affines/modeles-repris.txt').read().split('\n'):
    if l.strip():
        i,t=l.split('|',1); ex[i[:8]]=(i,t)
neuf={}
for f in glob.glob('scripts/questions/3e-objectifs-fonctions-affines-*/O*.json'):
    d=json.load(open(f)); neuf[f.split('/')[-1].split('-')[0]]=(d['id'],d['title'])
liste=J[J.index('## Liste validée'):J.index('## Paquets')]
groupe=None; objs={}
for l in liste.split('\n'):
    m=re.match(r'\*\*(.+)\*\*$',l)
    if m: groupe=m[1]
    m=re.match(r'(\d+)\. (.+)',l)
    if m: objs[int(m[1])]=dict(content=m[2],group_name=groupe,entrainer=[],tester=[])
vus=set()
for l in J[J.index('## Paquets'):].split('\n'):
    c=[x.strip() for x in l.split('|')]
    if len(c)<5 or not re.match(r'\d',c[1]): continue
    k=re.match(r'(?:O\d+[abc] = )?`(\w{8})`|(O\d+[abc])',c[2]); k=k[1] or k[2]; vus.add(k)
    i,t=(ex if k in ex else neuf)[k]
    for n in c[1].split(','):
        for p,key in (('E','entrainer'),('T','tester')):
            if p in c[3]: objs[int(n)][key].append(dict(templateId=i,modele=t))
print('non utilisés', (set(neuf)|set(ex))-vus)
for n,o in objs.items(): print(n,len(o['entrainer']),len(o['tester']),o['content'])
out=dict(modeleDeChapitre=dict(titre='Lire une droite : les fonctions affines',id='112d8ebb-68c8-4ca2-b96a-d6f2903632fd'),section='Les exercices',seriesRemplacees=SERIES,objectifs=[objs[n] for n in sorted(objs)])
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent='\t')
