# Étape 4 : écrit le fichier des objectifs depuis les paquets du journal. À lancer depuis la racine du worktree :
#   python3 docs/wip/questions/objectifs-3e-fonctions/objectifs.py scripts/objectifs/chapitres/3-fonctions.json
import re,json,glob,sys
# Séries proposées au retrait (étape 5) : accord de David le 2026-12-31
SERIES=[
    dict(id='e976abbb-9040-4b4a-8220-187138218e4a',titre='3e · Avec une formule · Applications'),
    dict(id='7f2c5fa7-ddd3-498d-99ab-d4a55964d845',titre='3e · Avec un tableau de valeurs · Applications'),
    dict(id='e5449f9b-c01a-46c1-9a78-bc817ed7c673',titre='3e · Avec une courbe · Applications'),
    dict(id='ea44ec39-ea42-47c1-af78-b29ee058b88e',titre="3e · Une grandeur en fonction d'une autre · Problèmes"),
    dict(id='a0d0ebbe-30b4-4cc2-9466-fc24cb66428b',titre='3e · Structurer un programme · Algorithmes'),
]
J=open('docs/archive/wip/objectifs-3e-fonctions-progress.md').read()
ex={}
for l in open('docs/wip/questions/objectifs-3e-fonctions/modeles-repris.txt').read().split('\n'):
    if l.strip():
        i,t=l.split('|',1); ex[i[:8]]=(i,t)
neuf={}
for f in glob.glob('scripts/questions/3e-objectifs-fonctions-*/*.json'):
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
    k=re.match(r'`(\w{8})`|(O\d+[ab])',c[2]); k=k[1] or k[2]; vus.add(k)
    i,t=(ex if k in ex else neuf)[k]
    for n in c[1].split(','):
        for p,key in (('E','entrainer'),('T','tester')):
            if p in c[3]: objs[int(n)][key].append(dict(templateId=i,modele=t))
print('non utilisés', (set(neuf)|set(ex))-vus)
for n,o in objs.items(): print(n,len(o['entrainer']),len(o['tester']),o['content'])
out=dict(modeleDeChapitre=dict(titre='Décrire une dépendance : la notion de fonction',id='c6382096-af98-4b72-8ddb-8f1befe9dd31'),section='Les exercices',seriesRemplacees=SERIES,objectifs=[objs[n] for n in sorted(objs)])
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent='\t')
