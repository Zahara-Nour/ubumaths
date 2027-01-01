# Étape 4 : écrit le fichier des objectifs depuis les paquets du journal. À lancer depuis la racine du worktree :
#   python3 docs/wip/questions/objectifs-3e-fonctions-lineaires/objectifs.py scripts/objectifs/chapitres/3-fonctions-lineaires.json
import re,json,glob,sys
# Séries retirées (étape 5) : à remplir après l'accord de David
SERIES=[]
J=open('docs/wip/objectifs-3e-fonctions-lineaires-progress.md').read()
ex={}
for l in open('docs/wip/questions/objectifs-3e-fonctions-lineaires/modeles-repris.txt').read().split('\n'):
    if l.strip():
        i,t=l.split('|',1); ex[i[:8]]=(i,t)
neuf={}
for f in glob.glob('scripts/questions/3e-objectifs-fonctions-lineaires-*/*.json'):
    d=json.load(open(f)); neuf[f.split('/')[-1].split('-')[0]]=(d['id'],d['title'])
liste=J[J.index('## Étape 1'):J.index('## Étape 2')]
groupe=None; objs={}
for l in liste.split('\n'):
    m=re.match(r'\*\*(.+)\*\*$',l)
    if m: groupe=m[1]
    m=re.match(r'(\d+)\. (.+)',l)
    if m: objs[int(m[1])]=dict(content=re.sub(r' \((3-\d+(, )?)+\)$','',m[2]),group_name=groupe,entrainer=[],tester=[])
vus=set()
for l in J[J.index('## Étape 2'):].split('\n'):
    c=[x.strip() for x in l.split('|')]
    if len(c)<5 or not re.match(r'\d',c[1]): continue
    k=re.match(r'`(\w{8})`|(O\d+[abc])',c[2]); k=k[1] or k[2]; vus.add(k)
    i,t=(ex if k in ex else neuf)[k]
    for n in c[1].split(','):
        for p,key in (('E','entrainer'),('T','tester')):
            if p in c[3]: objs[int(n)][key].append(dict(templateId=i,modele=t))
print('non utilisés', (set(neuf)|set(ex))-vus)
for n,o in objs.items(): print(n,len(o['entrainer']),len(o['tester']),o['content'])
out=dict(modeleDeChapitre=dict(titre='Modéliser la proportionnalité : les fonctions linéaires',id='71427326-b72f-4693-9f11-c5a1740d8049'),section='Les exercices',seriesRemplacees=SERIES,objectifs=[objs[n] for n in sorted(objs)])
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent='\t')
